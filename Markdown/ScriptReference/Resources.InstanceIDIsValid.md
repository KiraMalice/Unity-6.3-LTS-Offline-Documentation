---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Resources.InstanceIDIsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Resources.InstanceIDIsValid.html"
source_sha256: e9c9cd0a4b5fe5965ea50fc73ab36c7a9af2ce53b0273d1210ea27b47fd3b6ed
---

**Method group is Obsolete**

# [Resources](Resources.md).InstanceIDIsValid

## Declaration

```csharp
Obsolete 


public static bool InstanceIDIsValid(int instanceId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceID | ID of an Object. |

### Description

Returns true if the given instance ID corresponds to a valid Object in memory. The Object could have been deleted or not loaded into memory yet.
