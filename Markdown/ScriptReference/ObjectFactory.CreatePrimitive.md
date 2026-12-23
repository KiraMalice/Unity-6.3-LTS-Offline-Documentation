---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectFactory.CreatePrimitive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectFactory.CreatePrimitive.html"
source_sha256: 53cf3b8d08cfeb76a3e06e23c4eb8522e7f06afd0d8830883572b4cf5df40192
---

# [ObjectFactory](ObjectFactory.md).CreatePrimitive

## Declaration

```csharp
public static GameObject CreatePrimitive(PrimitiveType type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of primitive to create. |

### Description

Creates a GameObject primitive with Undo support. The created primitive will have any existing Preset applied to it, see [Preset Manager](../Manual/class-PresetManager.md).

```csharp
using UnityEngine;
using UnityEditor;

public class CreatePrimitiveExample
{
    [MenuItem("ObjectFactoryExample/Create Cube GameObject")]
    public void CreateCubeEditor()
    {
        Selection.activeGameObject = ObjectFactory.CreatePrimitive(PrimitiveType.Cube);
    }
}
```
