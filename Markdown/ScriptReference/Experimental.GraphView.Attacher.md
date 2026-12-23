---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.Attacher.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.Attacher.html"
source_sha256: 34e032b9f73a5c66e913ee08ab0fece2e8193a7935b71693cad5090cc7588579
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# Attacher

class in
UnityEditor.Experimental.GraphView

## Declaration

```csharp

```

### Description

Helper object that attaches a visual element next to its target, regarless of their respective location in the visual tree hierarchy.

The Attacher will monitor the position of the target and move the attached element accordingly.

### Properties

| Property | Description |
| --- | --- |
| [alignment](Experimental.GraphView.Attacher-alignment.md) | Relative alignment between the attached element and the target. |
| [distance](Experimental.GraphView.Attacher-distance.md) | The distance between the attached element and the target. |
| [element](Experimental.GraphView.Attacher-element.md) | The element that is attached to the target element. |
| [offset](Experimental.GraphView.Attacher-offset.md) | An absolute offset added to the element position after placement. |
| [target](Experimental.GraphView.Attacher-target.md) | The target element. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Attacher](Experimental.GraphView.Attacher-ctor.md) | Attaches a visual element next to its target, regarless of their respective locations in the visual tree hierarchy. |

### Public Methods

| Method | Description |
| --- | --- |
| [Detach](Experimental.GraphView.Attacher.Detach.md) | Stop monitoring the target element and postioning the attached element. |
| [Reattach](Experimental.GraphView.Attacher.Reattach.md) | Starts monitoring target element position changes and places the attached element accordingly. |
