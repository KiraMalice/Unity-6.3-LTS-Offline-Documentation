---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectFactory.CreateInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectFactory.CreateInstance.html"
source_sha256: 1bc65d6ad84767ecd885a2e18aa1135ce3deefbcf792fe439352e5f1a2037d6f
---

# [ObjectFactory](ObjectFactory.md).CreateInstance

## Declaration

```csharp
public static Object CreateInstance(Type type);
```

## Declaration

```csharp
public static T CreateInstance();
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of instance to create. |

### Description

Create a new instance of the given type.

Use this method to create any type of serialized object in the Editor. The created instance uses default values.

```csharp
using UnityEngine;
using UnityEditor;

public class CreateInstanceExample
{
    [MenuItem("ObjectFactoryExample/Create Material Asset")]
    public void CreateMaterialEditor()
    {
        Material material = ObjectFactory.CreateInstance<Material>();
        material.shader = Shader.Find("Transparent/Diffuse");
        AssetDatabase.CreateAsset(material, "Assets/newMaterial.mat");
    }
}
```
