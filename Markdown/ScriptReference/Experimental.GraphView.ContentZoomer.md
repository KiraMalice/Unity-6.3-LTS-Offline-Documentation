---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.ContentZoomer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.ContentZoomer.html"
source_sha256: 4471256a1ea58e16e6252cffbbff08cd269151da9a3e2bc9c5bb0d17aea9e2f4
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# ContentZoomer

class in
UnityEditor.Experimental.GraphView

/

Inherits from:[UIElements.Manipulator](UIElements.Manipulator.md)

## Declaration

```csharp

```

### Description

Manipulator that allows zooming in GraphView.

### Static Properties

| Property | Description |
| --- | --- |
| [DefaultMaxScale](Experimental.GraphView.ContentZoomer.DefaultMaxScale.md) | Default max zoom level. |
| [DefaultMinScale](Experimental.GraphView.ContentZoomer.DefaultMinScale.md) | Default min zoom level. |
| [DefaultReferenceScale](Experimental.GraphView.ContentZoomer.DefaultReferenceScale.md) | Default reference zoom level. |
| [DefaultScaleStep](Experimental.GraphView.ContentZoomer.DefaultScaleStep.md) | Default zoom step. |

### Properties

| Property | Description |
| --- | --- |
| [maxScale](Experimental.GraphView.ContentZoomer-maxScale.md) | Max zoom level. |
| [minScale](Experimental.GraphView.ContentZoomer-minScale.md) | Min zoom level. |
| [referenceScale](Experimental.GraphView.ContentZoomer-referenceScale.md) | Reference zoom level. |
| [scaleStep](Experimental.GraphView.ContentZoomer-scaleStep.md) | Zoom step: percentage of variation between a zoom level and the next. For example, with a value of 0.15, which represents 15%, a zoom level of 200% will become 230% when zooming in. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ContentZoomer](Experimental.GraphView.ContentZoomer-ctor.md) | ContentZoomer constructor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [RegisterCallbacksOnTarget](Experimental.GraphView.ContentZoomer.RegisterCallbacksOnTarget.md) | Called to register click event callbacks on the target element. |
| [UnregisterCallbacksFromTarget](Experimental.GraphView.ContentZoomer.UnregisterCallbacksFromTarget.md) | Called to unregister event callbacks from the target element. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [target](UIElements.Manipulator-target.md) | VisualElement being manipulated. |
