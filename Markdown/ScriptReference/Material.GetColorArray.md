---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetColorArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetColorArray.html"
source_sha256: 3362eb937e4cec09db004efe5fda4d75c8f6721a4ba45469a473236c82b81a64
---

# [Material](Material.md).GetColorArray

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Color[] GetColorArray(string name);
```

## Declaration

```csharp
public Color[] GetColorArray(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a named color array.

It is just an alias to [GetVectorArray](Material.GetVectorArray.md), only colors are cast to vectors. No sRGB-linear conversion is done during the function call.  
  
Additional resources: [SetColorArray](Material.SetColorArray.md), [GetVectorArray](Material.GetVectorArray.md).

---

## Declaration

```csharp
public void GetColorArray(string name,
List<Color> values);
```

## Declaration

```csharp
public void GetColorArray(int nameID,
List<Color> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |
| values | The list to hold the returned array. |

### Description

Fetch a named color array into a list.

The list will be resized to the array size, or cleared if such property doesn't exist. Memory allocation is guaranteed not to happen during the function call.
