---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Canvas-rootCanvas.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Canvas-rootCanvas.html"
source_sha256: d25815765193c555c85acef25e59f46c918568d89355c451d7c614dc7a084b25
---

# [Canvas](Canvas.md).rootCanvas

## Declaration

```csharp
public Canvas rootCanvas;
```

### Description

Returns the [Canvas](Canvas.md) closest to root, by checking through each parent and returning the last canvas found. If no other canvas is found then the canvas will return itself.

Additional resources: [isRootCanvas](Canvas-isRootCanvas.md).
