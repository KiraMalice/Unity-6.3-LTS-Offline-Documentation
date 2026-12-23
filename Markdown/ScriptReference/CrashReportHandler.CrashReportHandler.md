---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CrashReportHandler.CrashReportHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CrashReportHandler.CrashReportHandler.html"
source_sha256: f8590dc139c5e5bb303fd74eebacc87d149b4718dcea904ee979a117cd31c53a
---

# CrashReportHandler

class in
UnityEngine.CrashReportHandler

## Declaration

```csharp

```

### Description

Engine API for CrashReporting Service.

### Static Properties

| Property | Description |
| --- | --- |
| [enableCaptureExceptions](CrashReportHandler.CrashReportHandler-enableCaptureExceptions.md) | This Boolean field will cause CrashReportHandler to capture exceptions when set to true. By default enable capture exceptions is true. |
| [logBufferSize](CrashReportHandler.CrashReportHandler-logBufferSize.md) | The Performance Reporting service will keep a buffer of up to the last X log messages (Debug.Log, etc) to send along with crash reports. The default is 10 log messages, the max is 50. Set this to 0 to disable capture of logs with your crash reports. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetUserMetadata](CrashReportHandler.CrashReportHandler.GetUserMetadata.md) | Get a custom crash report metadata field that has been set. |
| [SetUserMetadata](CrashReportHandler.CrashReportHandler.SetUserMetadata.md) | Set a custom metadata key-value pair to be included with crash reports. |
