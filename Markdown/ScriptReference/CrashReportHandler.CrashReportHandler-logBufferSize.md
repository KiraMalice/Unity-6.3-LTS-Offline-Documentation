---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CrashReportHandler.CrashReportHandler-logBufferSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CrashReportHandler.CrashReportHandler-logBufferSize.html"
source_sha256: 887d169a6f9294b17c6ec1c45d3f0f346dd8195ec58ed9b5a127035dea3cc59a
---

# [CrashReportHandler](CrashReportHandler.CrashReportHandler.md).logBufferSize

## Declaration

```csharp
public static uint logBufferSize;
```

### Description

The Performance Reporting service will keep a buffer of up to the last X log messages (Debug.Log, etc) to send along with crash reports. The default is 10 log messages, the max is 50. Set this to 0 to disable capture of logs with your crash reports.
