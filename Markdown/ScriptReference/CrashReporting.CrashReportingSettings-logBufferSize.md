---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CrashReporting.CrashReportingSettings-logBufferSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CrashReporting.CrashReportingSettings-logBufferSize.html"
source_sha256: ed00a30883ce46a7dfb54a475b256146d60a9c75c5c125ddd314e7d45f0e6f76
---

# [CrashReportingSettings](CrashReporting.CrashReportingSettings.md).logBufferSize

## Declaration

```csharp
public static uint logBufferSize;
```

### Description

The Performance Reporting service will keep a buffer of up to the last X log messages (Debug.Log, etc) to send along with crash reports. The default is 10 log messages, the max is 50. Set this to 0 to disable capture of logs with your crash reports.
