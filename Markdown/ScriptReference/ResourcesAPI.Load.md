---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ResourcesAPI.Load.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ResourcesAPI.Load.html"
source_sha256: 947c439baabcafe3908b79da94a7568f65cb73e4210d43425fb4d13b76db3c86
---

# [ResourcesAPI](ResourcesAPI.md).Load

## Declaration

```csharp
protected Object Load(string path,
Type systemTypeInstance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path to the target resource to load. |
| systemTypeInstance | The requested asset's Type. |

### Returns

**Object**
The requested asset returned as an Object.

### Description

Override for customizing the behavior of the [Resources.Load](Resources.Load.md) function.
