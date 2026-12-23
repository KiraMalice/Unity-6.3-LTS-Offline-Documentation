---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow-minSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow-minSize.html"
source_sha256: 734d1b35919e5f9fb3b8f8ac5fafc6c268e1fa738fc2c5101fd7afa2dcc0a1c8
---

# [EditorWindow](EditorWindow.md).minSize

## Declaration

```csharp
public Vector2 minSize;
```

### Description

The minimum size of this window when it is floating or modal. The minimum size is not used when the window is docked.

An EditorWindow can be resized. The [minSize](EditorWindow-minSize.md) variable provides the minimum
width and height that is supported. This is typically a Vector2(100,100).
