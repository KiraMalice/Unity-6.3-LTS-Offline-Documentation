---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Repeat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Repeat.html"
source_sha256: ed5f6d36b3e5e96cf3b37391c079643be2d6d25b8509672f54f12f4d422780a7
---

# Repeat

enumeration

## Declaration

```csharp

```

### Description

Defines how the background is repeated.

### Properties

| Property | Description |
| --- | --- |
| [NoRepeat](UIElements.Repeat.NoRepeat.md) | The background-image isn't repeated. The image is only shown once. This is the default to keep background compatibility with unity-background-scale-mode. |
| [Space](UIElements.Repeat.Space.md) | The background-image is repeated as much as possible without clipping. The first and last image is pinned to either side of the element, and whitespace is distributed evenly between the images. |
| [Round](UIElements.Repeat.Round.md) | The background-image is repeated and squished or stretched to fill the space (no gaps). |
| [Repeat](UIElements.Repeat.Repeat.md) | The background image is repeated both vertically and horizontally. The last image will be clipped if it doesn't fit. |
