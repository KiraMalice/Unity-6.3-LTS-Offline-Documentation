---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CrashReporting.CrashReportingSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CrashReporting.CrashReportingSettings.html"
source_sha256: b894051164d926dff34a7a25660a2fa96d185285ade982878fed6eaca5cb9337
---

# CrashReportingSettings

class in
UnityEditor.CrashReporting

## Declaration

```csharp

```

### Description

Editor API for the Unity Services editor feature. Normally CrashReporting is enabled from the Services window, but if writing your own editor extension, this API can be used.

### Static Properties

| Property | Description |
| --- | --- |
| [captureEditorExceptions](CrashReporting.CrashReportingSettings-captureEditorExceptions.md) | This Boolean field will cause the CrashReporting feature in Unity to capture exceptions that occur in the editor while running in Play mode if true, or ignore those errors if false. |
| [enabled](CrashReporting.CrashReportingSettings-enabled.md) | This Boolean field will cause the CrashReporting feature in Unity to be enabled if true, or disabled if false. |
| [logBufferSize](CrashReporting.CrashReportingSettings-logBufferSize.md) | The Performance Reporting service will keep a buffer of up to the last X log messages (Debug.Log, etc) to send along with crash reports. The default is 10 log messages, the max is 50. Set this to 0 to disable capture of logs with your crash reports. |
