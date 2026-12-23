---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.StopProfileCapture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.StopProfileCapture.html"
source_sha256: ec7e8507a93bd1addc258c0ce0468bc14dc1f3721363099f54e90a4ffd2cf9a6
---

# [ContentBuildInterface](Build.Content.ContentBuildInterface.md).StopProfileCapture

## Declaration

```csharp
public static ContentBuildProfileEvent[] StopProfileCapture();
```

### Description

Returns an array of ContentBuildProfileEvent structs that contain information for each occuring event. Also stops the profile capture.

Throws an InvalidOperationException if no profile capture has started.
