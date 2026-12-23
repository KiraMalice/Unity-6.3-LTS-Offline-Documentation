---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UsageHints.MaskContainer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UsageHints.MaskContainer.html"
source_sha256: a38d91a768603746814ffde211b3be46b4b65e7990305b96709207183687a478
---

# [UsageHints](UIElements.UsageHints.md).MaskContainer

## Declaration

```csharp

```

### Description

Optimizes rendering of a [VisualElement](UIElements.VisualElement.md) that has multiple descendants with nested masks.

This option reduces stencil state changes and capitalizes on consecutive
mask push/pop operations for efficiency.  
  
Apply this option to a VisualElement with multiple nested masks among its descendants. For example, a child element
has the `overflow: hidden;` style with rounded corners or SVG background.  
  
The following illustration shows the number of batches in a single-level masking, a nested masking, and a nested masking with MaskContainer.
The yellow color indicates the masking elements. The orange color indicates the masking element with MaskContainer applied.
The numbers indicate the number of batches.  
  
![](../../StaticFiles/ScriptRefImages/MaskContainer.png)  
A: Single-level masking (1 batch)  
B: Nested masking (5 batches)  
C: Nested masking with MaskContainer (2 batches)  
  
**Note**: Don't use GroupTransform in scenarios with many subtrees, where each
subtree uses two or more levels of masking. This helps minimize consecutive
push/push or pop/pop operations.
