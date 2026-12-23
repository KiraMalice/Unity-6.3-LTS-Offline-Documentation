---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Apple.ReplayKit.ReplayKit.Discard.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Apple.ReplayKit.ReplayKit.Discard.html"
source_sha256: 8000b4af713ff4fdadd91f83c86ecb4d773a715533c75e84449adc634eb6ff30
---

**Method group is Obsolete**

# [ReplayKit](Apple.ReplayKit.ReplayKit.md).Discard

## Declaration

```csharp
Obsolete 


public static bool Discard();
```

### Returns

**bool**
A boolean value of True if the recording was discarded successfully or False if an error occurred.

### Description

Discard the current recording.

Discards the current recording, if it exists. Does nothing if there is no current recording.  
  
If ReplayKit.APIAvailable is false, this method does nothing and returns false.
