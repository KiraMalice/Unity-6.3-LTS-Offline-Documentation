---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpriteMaskInteraction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpriteMaskInteraction.html"
source_sha256: 4d3794111bbfa329e41a57ee912290185eab087c6a323607532d95647ec97e7c
---

# SpriteMaskInteraction

enumeration

## Declaration

```csharp

```

### Description

This enum controls the mode under which the sprite will interact with the masking system.

Sprites by default do not interact with masks [SpriteMaskInteraction.None](SpriteMaskInteraction.None.md).
A sprite can also be setup to be visible in presence of one or more masks [SpriteMaskInteraction.VisibleInsideMask](SpriteMaskInteraction.VisibleInsideMask.md) or to be visible on areas where no masks are present [SpriteMaskInteraction.VisibleOutsideMask](SpriteMaskInteraction.VisibleOutsideMask.md).

### Properties

| Property | Description |
| --- | --- |
| [None](SpriteMaskInteraction.None.md) | The sprite will not interact with the masking system. |
| [VisibleInsideMask](SpriteMaskInteraction.VisibleInsideMask.md) | The sprite will be visible only in areas where a mask is present. |
| [VisibleOutsideMask](SpriteMaskInteraction.VisibleOutsideMask.md) | The sprite will be visible only in areas where no mask is present. |
