---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ImmediateModeElement.ImmediateRepaint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ImmediateModeElement.ImmediateRepaint.html"
source_sha256: 4732b730d2aa987f71fde10df412fe65a3e966f0a78277198b3e65f1eabe53d0
---

# [ImmediateModeElement](UIElements.ImmediateModeElement.md).ImmediateRepaint

## Declaration

```csharp
protected void ImmediateRepaint();
```

### Description

Invoked during the repaint phase.

Here it is safe to use any rendering calls using the immediate Graphics api,
eg: Graphics.DrawTexture(contentRect, image); Graphics.DrawMesh, etc
The current transform matrix is set up so (0,0) correspond to the top-left corner of the element.
For IMGUI usage, please use the [IMGUIContainer](UIElements.IMGUIContainer.md) element.
