---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Apple.ReplayKit.ReplayKit.StopRecording.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Apple.ReplayKit.ReplayKit.StopRecording.html"
source_sha256: 10e0e4ba6a39ffb3b1a1a8be8d13ab357ba1a8ad9bff7166b7fb7ba5d89f7c41
---

**Method group is Obsolete**

# [ReplayKit](Apple.ReplayKit.ReplayKit.md).StopRecording

## Declaration

```csharp
Obsolete 


public static bool StopRecording();
```

### Returns

**bool**
A boolean value of True if recording stopped successfully or False if an error occurred.

### Description

Stop the current recording.

Stops the current recording, and makes it available for preview or discard, provided there are no errors. To show the recording, call Preview().  
  
If ReplayKit.APIAvailable is false, this method does nothing and returns false.
