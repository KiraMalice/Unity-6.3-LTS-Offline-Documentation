---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.LightDescription.TryGetProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.LightDescription.TryGetProperty.html"
source_sha256: c426bafd4bebd82a3c2b399498c7ceab659cce08b8705977b9b0c04b48170691
---

# [LightDescription](AssetImporters.LightDescription.md).TryGetProperty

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
Returns true if the property exists on the light. Returns false otherwise.

### Description

Retrieves the value of a specified light property.
