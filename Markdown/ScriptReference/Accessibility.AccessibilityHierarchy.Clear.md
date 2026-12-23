---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityHierarchy.Clear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityHierarchy.Clear.html"
source_sha256: 7fefcf012ec166722f0804cee64da67d70dabd708476b2eee0464954db2618b6
---

# [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy.md).Clear

## Declaration

```csharp
public void Clear();
```

### Description

Resets the hierarchy to an empty state, removing all nodes and the screen reader focus.

**Warning**: When this hierarchy is the [AssistiveSupport.activeHierarchy](Accessibility.AssistiveSupport-activeHierarchy.md), this method has a
non-trivial cost on the following platforms:

- **iOS**: Clearing the hierarchy has a high cost that scales with its size. Avoid calling this method frequently in performance-sensitive code.
- **macOS**: Clearing the hierarchy has a moderate cost that scales with its size. Calling this method frequently can affect performance.

Clearing an inactive hierarchy has no native cost.
