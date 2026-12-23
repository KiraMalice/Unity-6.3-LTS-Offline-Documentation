---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.EditorToolbarSlider-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.EditorToolbarSlider-ctor.html"
source_sha256: 2c5f936353393bbc42b5f4164c84d7eb9c13af64a0a510fbc902b8349f23dfe4
---

# EditorToolbarSlider Constructor

## Declaration

```csharp
public EditorToolbarSlider();
```

## Declaration

```csharp
public EditorToolbarSlider(string text,
float start,
float end);
```

## Declaration

```csharp
public EditorToolbarSlider(Texture2D icon,
float start,
float end);
```

## Declaration

```csharp
public EditorToolbarSlider(string text,
Texture2D icon,
float start,
float end);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | The text associated with the slider. |
| start | The start value of the slider, it has to be lower than the end value. |
| end | The end value of the slider, it has to be higher than the start value. |
| icon | The icon associated with the slider. |

### Description

Constructor for the [EditorToolbarSlider](Toolbars.EditorToolbarSlider.md).
