---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnTransformChildrenChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnTransformChildrenChanged.html"
source_sha256: e24d66df34928b0781e3c675e88b2177fecee609160319f7ccfa702c704bf6e4
---

# [MonoBehaviour](MonoBehaviour.md).OnTransformChildrenChanged()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Called when the list of direct children of a GameObject's Transform changes.

The following changes to direct children of a GameObject invoke `OnTransformChildrenChanged`:

- Adding a new child object to the GameObject's Transform.
- Removing a child object.
- Moving a child to a different parent.
- Changing the order of the direct children.

It makes no difference whether these actions are performed in the Hierarchy window or from code with APIs such as [Transform.SetParent](Transform.SetParent.md), [Object.Destroy](Object.Destroy.md), or [Transform.SetSiblingIndex](Transform.SetSiblingIndex.md).  
  
`OnTransformChildrenChanged` is only triggered by changes to the immediate (direct) children of the Transform. Changes to grandchildren or deeper descendants do not invoke this method on the parent.  
  
`OnTransformChildrenChanged` is called at runtime when a GameObject's direct children change. It can also be called in Edit mode if scripts use [ExecuteInEditMode](ExecuteInEditMode.md) or [ExecuteAlways](ExecuteAlways.md).  
  
Use this callback to respond to changes in your GameObject's immediate child hierarchy, such as updating UI elements, managing child object lists, or refreshing cached references.  
  
Additional resources: [MonoBehaviour.OnTransformParentChanged](MonoBehaviour.OnTransformParentChanged.md).

```csharp
// Attach this script to any GameObject (for example, an empty "Parent" object).
// Assign a UI Text component to the countText field in the Inspector.
// Add or remove children from the GameObject at runtime or in the Editor.

using UnityEngine;
using UnityEngine.UI;

public class ChildrenCounter : MonoBehaviour
{
    public Text countText;

    private void Start()
    {
        UpdateChildrenCount();
    }

    // Called by Unity when a child is added or removed
    private void OnTransformChildrenChanged()
    {
        UpdateChildrenCount();
    }

    private void UpdateChildrenCount()
    {
        int childrenCount = transform.childCount;
        if (countText != null)
        {
            countText.text = $"Children: {childrenCount}";
        }
    }
}
```
