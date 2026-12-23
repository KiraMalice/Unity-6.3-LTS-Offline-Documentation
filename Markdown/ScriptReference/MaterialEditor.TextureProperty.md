---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.TextureProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.TextureProperty.html"
source_sha256: aac3241464a772a90cfc5488a180fa5452910231466010609a37488582b8a4e5
---

# [MaterialEditor](MaterialEditor.md).TextureProperty

## Declaration

```csharp
public Texture TextureProperty(MaterialProperty prop,
string label);
```

## Declaration

```csharp
public Texture TextureProperty(MaterialProperty prop,
string label,
bool scaleOffset);
```

## Declaration

```csharp
public Texture TextureProperty(Rect position,
MaterialProperty prop,
string label);
```

## Declaration

```csharp
public Texture TextureProperty(Rect position,
MaterialProperty prop,
GUIContent label);
```

## Declaration

```csharp
public Texture TextureProperty(Rect position,
MaterialProperty prop,
string label,
bool scaleOffset);
```

## Declaration

```csharp
public Texture TextureProperty(Rect position,
MaterialProperty prop,
GUIContent label,
bool scaleOffset);
```

## Declaration

```csharp
public Texture TextureProperty(Rect position,
MaterialProperty prop,
string label,
string tooltip,
bool scaleOffset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Label for the field. |
| tooltip | Tooltip for the field. |
| scaleOffset | Draw scale / offset. |

### Description

Draw a property field for a texture shader property.
