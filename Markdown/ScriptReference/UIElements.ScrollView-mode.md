---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ScrollView-mode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ScrollView-mode.html"
source_sha256: 22b88b3458ea6f11290dd5d9d72f3177c76b61f00018545279875d87c130657d
---

# [ScrollView](UIElements.ScrollView.md).mode

## Declaration

```csharp
public UIElements.ScrollViewMode mode;
```

### Description

Controls how the ScrollView allows the user to scroll the contents.
[ScrollViewMode](UIElements.ScrollViewMode.md)

The default is [ScrollViewMode.Vertical](UIElements.ScrollViewMode.Vertical.md).
Writing to this property modifies the class list of the ScrollView according to the specified value of
[ScrollViewMode](UIElements.ScrollViewMode.md). When the value changes, the class list matching the old value is removed and
the class list matching the new value is added.
