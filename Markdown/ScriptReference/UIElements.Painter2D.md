---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Painter2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Painter2D.html"
source_sha256: d1e49ad21cb2beffe9f2532e0be86e97b43f7758b06803bb3e10ef9fc7cf4209
---

# Painter2D

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Object to draw 2D vector graphics.

The example below demonstrates how to use the Painter2D class to draw content in a [VisualElement](UIElements.VisualElement.md) with
the [VisualElement.generateVisualContent](UIElements.VisualElement-generateVisualContent.md) callback.  
  
You can also create a standalone [Painter2D.Painter2D](UIElements.Painter2D-ctor.md) object to draw content offscreen,
and use the [Painter2D.SaveToVectorImage](UIElements.Painter2D.SaveToVectorImage.md) method to save the painter content in a [VectorImage](UIElements.VectorImage.md) asset.

```csharp
 using UnityEngine;
 using UnityEngine.UIElements;

 [RequireComponent(typeof(UIDocument))]
 public class Painter2DExample : MonoBehaviour
 {
     public void OnEnable()
     {
         var doc = GetComponent<UIDocument>();
         doc.rootVisualElement.generateVisualContent += Draw;
     }

     void Draw(MeshGenerationContext ctx)
     {
         var painter = ctx.painter2D;
         painter.lineWidth = 10.0f;
         painter.lineCap = LineCap.Round;
         painter.strokeGradient = new Gradient() {
             colorKeys = new GradientColorKey[] {
                 new GradientColorKey() { color = Color.red, time = 0.0f },
                 new GradientColorKey() { color = Color.blue, time = 1.0f }
             }
         };
         painter.BeginPath();
         painter.MoveTo(new Vector2(10, 10));
         painter.BezierCurveTo(new Vector2(100, 100), new Vector2(200, 0), new Vector2(300, 100));
         painter.Stroke();
     }
 }
```

### Properties

| Property | Description |
| --- | --- |
| [dashOffset](UIElements.Painter2D-dashOffset.md) | The offset to the first dash to use when drawing paths using Stroke. |
| [fillColor](UIElements.Painter2D-fillColor.md) | The color used for fill paths when using Fill. |
| [fillGradient](UIElements.Painter2D-fillGradient.md) | The fill gradient to use when using. Fill. |
| [fillTexture](UIElements.Painter2D-fillTexture.md) | Texture2D to use when filling paths using Fill. |
| [lineCap](UIElements.Painter2D-lineCap.md) | The cap to use when drawing paths using Stroke. |
| [lineJoin](UIElements.Painter2D-lineJoin.md) | The join to use when drawing paths using Stroke. |
| [lineWidth](UIElements.Painter2D-lineWidth.md) | The line width of draw paths when using Stroke. |
| [miterLimit](UIElements.Painter2D-miterLimit.md) | When using LineJoin.Miter joins, this defines the limit on the ratio of the miter length to the stroke width before converting the miter to a bevel. |
| [strokeColor](UIElements.Painter2D-strokeColor.md) | The color of draw paths when using Stroke. |
| [strokeFillGradient](UIElements.Painter2D-strokeFillGradient.md) | The stroke fill gradient to use when using. Stroke. |
| [strokeGradient](UIElements.Painter2D-strokeGradient.md) | The stroke gradient to use when using Stroke. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Painter2D](UIElements.Painter2D-ctor.md) | Initializes an instance of Painter2D. |

### Public Methods

| Method | Description |
| --- | --- |
| [Arc](UIElements.Painter2D.Arc.md) | Adds an arc to the current sub-path to the provided position, radius and angles. |
| [ArcTo](UIElements.Painter2D.ArcTo.md) | Adds an arc to the current sub-path to the provided position using a control point. |
| [BeginPath](UIElements.Painter2D.BeginPath.md) | Begins a new path and empties the list of recorded sub-paths. |
| [BezierCurveTo](UIElements.Painter2D.BezierCurveTo.md) | Adds a cubic bezier curve to the current sub-path to the provided position using two control points. |
| [Clear](UIElements.Painter2D.Clear.md) | When created as a detached painter, clears the current content. Does nothing otherwise. |
| [ClosePath](UIElements.Painter2D.ClosePath.md) | Closes the current sub-path with a straight line. If the sub-path is already closed, this does nothing. |
| [Dispose](UIElements.Painter2D.Dispose.md) | Dispose the Painter2D object and free its internal unmanaged resources. |
| [Fill](UIElements.Painter2D.Fill.md) | Fills the currently defined path. |
| [GetDashPattern](UIElements.Painter2D.GetDashPattern.md) | Copies the current dash pattern into the provided span. |
| [LineTo](UIElements.Painter2D.LineTo.md) | Adds a straight line to the current sub-path to the provided position. |
| [MoveTo](UIElements.Painter2D.MoveTo.md) | Begins a new sub-path at the provied coordinate. |
| [PopClip](UIElements.Painter2D.PopClip.md) | Removes the most recently added clipping region. |
| [PushClip](UIElements.Painter2D.PushClip.md) | Uses the current path as a clipping region. This region clips subsequent Fill() and Stroke() operations. |
| [QuadraticCurveTo](UIElements.Painter2D.QuadraticCurveTo.md) | Adds a quadratic bezier curve to the current sub-path to the provided position using a control point. |
| [SaveToVectorImage](UIElements.Painter2D.SaveToVectorImage.md) | Saves the content of this Painter2D to a VectorImage object. |
| [SetDashPattern](UIElements.Painter2D.SetDashPattern.md) | Sets the dash pattern to use when drawing paths using Stroke. Use GetDashPattern to retrieve the current pattern. |
| [Stroke](UIElements.Painter2D.Stroke.md) | Strokes the currently defined path. |
