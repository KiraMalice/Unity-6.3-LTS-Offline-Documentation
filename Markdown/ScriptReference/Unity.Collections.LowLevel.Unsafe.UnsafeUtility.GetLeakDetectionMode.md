---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.GetLeakDetectionMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.UnsafeUtility.GetLeakDetectionMode.html"
source_sha256: a06f153b3b7c56491274d898a8ed0a802df5489123ebff8662686ef117c0500c
---

# [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md).GetLeakDetectionMode

## Declaration

```csharp
public static Unity.Collections.NativeLeakDetectionMode GetLeakDetectionMode();
```

### Returns

**NativeLeakDetectionMode**
The mode of leak detection:

- 1: Disabled
- 2: Enabled
- 3: Enabled with callstacks

### Description

Gets the mode of memory leak detection.
