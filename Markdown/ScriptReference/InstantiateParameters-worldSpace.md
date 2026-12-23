---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InstantiateParameters-worldSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InstantiateParameters-worldSpace.html"
source_sha256: 4210cc2b3ade0752685e329b62a8b8c62360fdf09d92bec927334f288513faa8
---

# [InstantiateParameters](InstantiateParameters.md).worldSpace

## Declaration

```csharp
public bool worldSpace;
```

### Description

Choose between world space or local space.

If set, the position and rotation provided to the method will be treated as world space. If no position and rotation are passed, the world position and rotation of the instance will match the world position and rotation of the orignal.
Similarly, if not set, the position and rotation provided to the method will be treated as local space. If no position and rotation are passed, the local position and rotation of the instance will match the local position and rotation of the orignal.
