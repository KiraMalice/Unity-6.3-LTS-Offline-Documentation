---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorBuildSettings.RemoveConfigObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorBuildSettings.RemoveConfigObject.html"
source_sha256: 02e1a6012ce077611cbd27e541c0d5a5241ca674421f176e0f8cd6d11159b948
---

# [EditorBuildSettings](EditorBuildSettings.md).RemoveConfigObject

## Declaration

```csharp
public static bool RemoveConfigObject(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name in string format of the config object reference to be removed. This is the name given to the object when the reference is first created. Note: This may be different than the object name as an object can be added multiple times with different names. |

### Returns

**bool**
Returns true if the reference was found and removed, otherwise false.

### Description

Remove a config object reference by name.
