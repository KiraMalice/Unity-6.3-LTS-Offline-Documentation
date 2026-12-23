---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.FocusChangeDirection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.FocusChangeDirection.html"
source_sha256: b443f1d486e782c647ad1af981db332d68b600d074d7dcbef3b7dd82e8da79d2
---

# FocusChangeDirection

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Base class for defining in which direction the focus moves in a focus ring.

Focus ring implementations can move the focus in various direction; they can derive from this class to formalize the various ways the focus can change from one element to the other.

### Static Properties

| Property | Description |
| --- | --- |
| [lastValue](UIElements.FocusChangeDirection-lastValue.md) | Last value for the direction defined by this class. |
| [none](UIElements.FocusChangeDirection-none.md) | The null direction. This is usually used when the focus stays on the same element. |
| [unspecified](UIElements.FocusChangeDirection-unspecified.md) | Focus came from an unspecified direction, for example after a mouse down. |
