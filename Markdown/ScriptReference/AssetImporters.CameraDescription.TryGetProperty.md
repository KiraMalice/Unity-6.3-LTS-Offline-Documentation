---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.CameraDescription.TryGetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.CameraDescription.TryGetProperty.html"
source_sha256: 01765600099b2d82074c5ee87f34373f03a61c0efeaa8eb90ed12b88542838df
---

# [CameraDescription](AssetImporters.CameraDescription.md).TryGetProperty

## Declaration

```csharp
public bool TryGetProperty(string propertyName,
out float value);
```

## Declaration

```csharp
public bool TryGetProperty(string propertyName,
out Vector4 value);
```

## Declaration

```csharp
public bool TryGetProperty(string propertyName,
out string value);
```

## Declaration

```csharp
public bool TryGetProperty(string propertyName,
out int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyName | Name of the property. |
| value | The retrieved value. |

### Returns

**bool**
Returns true if the property exists on the camera. Returns false otherwise.

### Description

Retrieves the value of a specified camera property.
