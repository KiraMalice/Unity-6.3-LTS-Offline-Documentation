---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectFactory.AddComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectFactory.AddComponent.html"
source_sha256: 226077c34522ea1eeae27d339d92ec0b3f9ac7ffa72e3250b15230a95b99a428
---

# [ObjectFactory](ObjectFactory.md).AddComponent

## Declaration

```csharp
public static Component AddComponent(GameObject gameObject,
Type type);
```

## Declaration

```csharp
public static T AddComponent(GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The GameObject to add the new component to. |
| type | The type of component to create and add to the GameObject. |

### Returns

**Component**
Returns the component that was created and added to the GameObject.

### Description

Creates a new component and adds it to the specified GameObject.

```csharp
using UnityEngine;
using UnityEditor;

public class CreateComponentExample
{
    [MenuItem("ObjectFactoryExample/Add Camera to Selection")]
    public void AddDefaultComponentEditor()
    {
        if (Selection.activeGameObject != null)
        {
            Camera camera = ObjectFactory.AddComponent<Camera>(Selection.activeGameObject);
        }
    }
}
```
