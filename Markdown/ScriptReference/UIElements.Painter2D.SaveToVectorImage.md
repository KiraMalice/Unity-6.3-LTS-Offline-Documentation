---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Painter2D.SaveToVectorImage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Painter2D.SaveToVectorImage.html"
source_sha256: a393754fe97f96384f806e5394642b15292cd97fb3e5b174c2e8117b262711d4
---

# [Painter2D](UIElements.Painter2D.md).SaveToVectorImage

## Declaration

```csharp
public bool SaveToVectorImage(UIElements.VectorImage vectorImage);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vectorImage | The VectorImage object that will be initialized with this painter. This object should not be null. |

### Returns

**bool**
True if the VectorImage initialization succeeded. False otherwise.

### Description

Saves the content of this [Painter2D](UIElements.Painter2D.md) to a [VectorImage](UIElements.VectorImage.md) object.

The size and content of the vector image will be determined from the bounding-box of the visible content of the painter object.
Any offset of the visible content will not be saved in the vector image.
