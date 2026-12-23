---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.StartProfileCapture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.StartProfileCapture.html"
source_sha256: f9a6217c5c46c192b2a1bca6fd6b283f2f28386cef08232ea5e010f7b40908a6
---

# [ContentBuildInterface](Build.Content.ContentBuildInterface.md).StartProfileCapture

## Declaration

```csharp
public static void StartProfileCapture(Build.Content.ProfileCaptureOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| options | Used to filter captured events. |

### Description

Starts a profile capture to record content build profile events.

Throws an InvalidOperationException if the previous profile capture hasn't stopped.
