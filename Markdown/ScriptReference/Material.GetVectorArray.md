---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetVectorArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetVectorArray.html"
source_sha256: a1257d0a1868da655c41282426d4b7fcc99d83a039b08e9993698469474ed40a
---

# [Material](Material.md).GetVectorArray

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Vector4[] GetVectorArray(string name);
```

## Declaration

```csharp
public Vector4[] GetVectorArray(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |

### Description

Get a named vector array.

Additional resources: [SetVectorArray](Material.SetVectorArray.md).

---

## Declaration

```csharp
public void GetVectorArray(string name,
List<Vector4> values);
```

## Declaration

```csharp
public void GetVectorArray(int nameID,
List<Vector4> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| values | The list to hold the returned array. |

### Description

Fetch a named vector array into a list.

The list will be resized to the array size, or cleared if such property doesn't exist. Memory allocation is guaranteed not to happen during the function call.
