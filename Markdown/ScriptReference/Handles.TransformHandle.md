---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.TransformHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.TransformHandle.html"
source_sha256: 32b57f2923d2598aac46f09f629d1063305921c03131abb48d2c75150c78110b
---

# [Handles](Handles.md).TransformHandle

## Declaration

```csharp
public static void TransformHandle(ref Vector3 position,
ref Quaternion rotation,
ref Vector3 scale);
```

## Declaration

```csharp
public static void TransformHandle(ref Vector3 position,
ref Quaternion rotation,
ref float uniformScale);
```

## Declaration

```csharp
public static void TransformHandle(ref Vector3 position,
ref Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the handle. |
| rotation | The orientation of the handle in 3D space. |
| scale | Scale value to modify. |
| uniformScale | Uniform scale value to modify. |

### Description

Creates a transform handle.

This handle behaves like the built-in transform tool in Unity, with the option to display all scale handles, only the non-uniform scale handle, or no scale handles.
Different signature variants will only display controls handles for arguments that have the ref modifier, allowing you to opt in to only those control handles you require.
