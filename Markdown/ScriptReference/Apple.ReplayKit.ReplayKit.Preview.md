---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Apple.ReplayKit.ReplayKit.Preview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Apple.ReplayKit.ReplayKit.Preview.html"
source_sha256: cdecd5c6ed8520b1728f8c0a81ce4799bf0eed50e85d42ed09536d1c7b1bb0d2
---

**Method group is Obsolete**

# [ReplayKit](Apple.ReplayKit.ReplayKit.md).Preview

## Declaration

```csharp
Obsolete 


public static bool Preview();
```

### Returns

**bool**
A boolean value of True if the video preview window opened successfully or False if an error occurred.

### Description

Preview the current recording

Opens a new iOS-specific video preview as a modal window. The preview screen has options to trim, cut and share the recording via the built-in iOS share panel.  
  
If ReplayKit.APIAvailable is false, this method does nothing and returns false.
