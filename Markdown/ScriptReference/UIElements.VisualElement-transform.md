---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-transform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-transform.html"
source_sha256: 1f323a080af391c5c38860f2d0c385f74d2587a0960fb394546bed84fc50ec6e
---

**Method group is Obsolete**

# [VisualElement](UIElements.VisualElement.md).transform

## Declaration

```csharp
Obsolete 

public UIElements.ITransform transform;
```

### Description

Returns a transform styles object for this VisualElement.

The transform styles object contains the position, rotation, scale style properties of this VisualElement.
**Note**: This transform object is different and separate from the GameObject Transform MonoBehaviour.
The three interface members write to the visual element's inline style and read from the resolved style.
However, the [VisualElement.style](UIElements.VisualElement-style.md) API offers more features and is the recommended approach.
For example, you can set translate and position as percentages through the [VisualElement.style](UIElements.VisualElement-style.md) API.
  
  
The following example reads the current position, rotation, and scale from the resolvedStyle of a
VisualElement, then updates the style properties with these values.

```csharp
         var visualElement = new VisualElement();
         Vector3 position = visualElement.resolvedStyle.translate;
         visualElement.style.translate = new Translate(position.x, position.y, position.z);
         Quaternion rotation = visualElement.resolvedStyle.rotate.ToQuaternion();
         visualElement.style.rotate = new Rotate(rotation);
         Vector3 scale = visualElement.resolvedStyle.scale.value;
         visualElement.style.scale = new Scale((Vector2) scale);
```
