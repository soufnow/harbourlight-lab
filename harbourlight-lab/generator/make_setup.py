"""Write setup.kql: one paste-and-run script that builds the whole lab in a free ADX cluster."""
import json, os
D = os.path.join(os.path.dirname(__file__), "..", "data")
BASE_URL = "https://raw.githubusercontent.com/soufnow/harbourlight-lab/main/harbourlight-lab/data/"  # set after repo exists

SCHEMAS = {
 "SigninLogs": "TimeGenerated:datetime, UserPrincipalName:string, UserDisplayName:string, AppDisplayName:string, IPAddress:string, Location:string, ResultType:string, ResultDescription:string, AuthenticationRequirement:string, ClientAppUsed:string, UserAgent:string, DeviceDetail:dynamic, LocationDetails:dynamic, CorrelationId:string",
 "EmailEvents": "TimeGenerated:datetime, NetworkMessageId:string, SenderFromAddress:string, SenderFromDomain:string, SenderIPv4:string, RecipientEmailAddress:string, Subject:string, DeliveryAction:string, ThreatTypes:string, AttachmentCount:int, UrlCount:int",
 "EmailUrlInfo": "TimeGenerated:datetime, NetworkMessageId:string, Url:string, UrlDomain:string",
 "UrlClickEvents": "TimeGenerated:datetime, AccountUpn:string, Url:string, ActionType:string, IPAddress:string, NetworkMessageId:string",
 "OfficeActivity": "TimeGenerated:datetime, UserId:string, Operation:string, OfficeWorkload:string, ClientIP:string, OfficeObjectId:string, Parameters:string",
 "AuditLogs": "TimeGenerated:datetime, OperationName:string, InitiatedBy:string, TargetUser:string, Result:string",
 "DeviceProcessEvents": "TimeGenerated:datetime, DeviceName:string, AccountName:string, FileName:string, FolderPath:string, ProcessCommandLine:string, InitiatingProcessFileName:string, InitiatingProcessCommandLine:string",
 "SecurityEvent": "TimeGenerated:datetime, Computer:string, EventID:int, Activity:string, Account:string, LogonType:int, IpAddress:string, NewProcessName:string, CommandLine:string, ParentProcessName:string, TaskName:string",
 "DeviceNetworkEvents": "TimeGenerated:datetime, DeviceName:string, ActionType:string, LocalIP:string, RemoteIP:string, RemotePort:int, RemoteUrl:string, InitiatingProcessFileName:string",
 "CommonSecurityLog": "TimeGenerated:datetime, DeviceVendor:string, DeviceProduct:string, SourceIP:string, DestinationIP:string, DestinationPort:int, SentBytes:long, ReceivedBytes:long, DeviceAction:string, RequestURL:string",
 "DeviceLogonEvents": "TimeGenerated:datetime, DeviceName:string, AccountName:string, LogonType:string, ActionType:string, RemoteIP:string",
}
answers = json.load(open(f"{D}/answers_key.json"))
cmds = []
for t, schema in SCHEMAS.items():
    cmds.append(
        f".set-or-replace {t} <|\n"
        f"let LabShift = 7d * toint((startofday(now()) - datetime(2026-12-01)) / 7d);\n"
        f"externaldata({schema})\n"
        f"[h@\"{BASE_URL}{t}.csv\"]\n"
        f"with (format=\"csv\", ignoreFirstRecord=true)\n"
        f"| extend TimeGenerated = TimeGenerated + LabShift")
rows = ",\n".join(f'"{a["DrillId"]}", "{a["AnswerHash"]}"' for a in answers)
cmds.append(f".set-or-replace Answers <|\ndatatable(DrillId:string, AnswerHash:string)\n[\n{rows}\n]")
cmds.append(".create-merge table Progress (DrillId:string, Result:string, CheckedAt:datetime)")
cmds.append(
 ".create-or-alter function with (docstring=\"Check a drill answer: CheckDrill('3.1', 'your answer')\") CheckDrill(drill:string, answer:string) {\n"
 "Answers\n| where DrillId == drill\n"
 "| extend Result = iff(AnswerHash == hash_sha256(tolower(trim(@\"\\s+\", replace_string(answer, \",\", \"\")))), \"Correct\", \"Not yet - try again\")\n"
 "| project DrillId, Result, CheckedAt = now()\n}")
cmds.append(
 ".create-or-alter function with (docstring=\"Your overall lab score\") MyScore() {\n"
 "let total = toscalar(Answers | count);\n"
 "Progress\n| where Result == \"Correct\"\n| summarize Solved = dcount(DrillId)\n"
 "| extend Total = total, Percent = round(100.0 * Solved / total, 0)\n}")
header = ("// Harbourlight Logistics lab - setup script\n"
          "// 'KQL for SOC Analysts' by Adam Ward\n"
          "// Paste this whole script into your free Azure Data Explorer cluster, select the database\n"
          "// 'Harbourlight', and press Run. It takes about a minute. Safe to run again at any time:\n"
          "// it rebuilds the lab from scratch (your Progress table is kept).\n\n")
script = header + ".execute database script <|\n" + "\n\n".join(cmds) + "\n"
open(f"{D}/../setup.kql", "w").write(script)
print(script[:1500]); print("...", len(script), "chars")
