---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object.FindObjectsOfTypeAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object.FindObjectsOfTypeAll.html"
source_sha256: 61b5d881f400d99cbdd0393eff0c062c60c82d3e07bf21704bac6f834f2d531b
---

**Method group is Obsolete**

# [Object](Object.md).FindObjectsOfTypeAll

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp
Obsolete 


public static Object[] FindObjectsOfTypeAll(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of object to find. |

### Returns

**Object[]**
The array of objects found matching the type specified.

### Description

Returns a list of all active and inactive loaded objects of Type `type`.

It will return no assets (meshes, textures, prefabs, etc.).  
  
Be aware that when running in the editor, this function will also return hidden objects used by Unity itself such as the Scene view camera and preview camera.  
  
Please note that this function is very slow. It is not recommended to use this function every frame.
In most cases you can use the singleton pattern instead.
