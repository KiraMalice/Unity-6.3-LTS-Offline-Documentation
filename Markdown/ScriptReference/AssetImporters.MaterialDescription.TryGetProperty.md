---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.MaterialDescription.TryGetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.MaterialDescription.TryGetProperty.html"
source_sha256: 854a8f23def7b32bbe3a47cc7260d10aec4fe8cc66106d47f3aa1ecedbafc3e1
---

# [MaterialDescription](AssetImporters.MaterialDescription.md).TryGetProperty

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
out AssetImporters.TexturePropertyDescription value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyName | Name of the property. |
| value | The retrieved value. |

### Returns

**bool**
Returns true if the property exists on the material. Returns false otherwise.

### Description

Retrieves the value of a specified material property.
