---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderGUI.FindProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderGUI.FindProperty.html"
source_sha256: d94bd01d61d08cda2c5cae43aff67da3a627e17966cbc1cd090f878cacbfc905
---

# [ShaderGUI](ShaderGUI.md).FindProperty

## Declaration

```csharp
protected static MaterialProperty FindProperty(string propertyName,
MaterialProperty[] properties);
```

## Declaration

```csharp
protected static MaterialProperty FindProperty(string propertyName,
MaterialProperty[] properties,
bool propertyIsMandatory);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propertyName | The name of the material property. |
| properties | The array of available material properties. |
| propertyIsMandatory | If true then this method will throw an exception if a property with propertyName was not found. |

### Returns

**MaterialProperty**
The material property found, otherwise null.

### Description

Find shader properties.

This is a utility method that finds a MaterialProperty by name.
