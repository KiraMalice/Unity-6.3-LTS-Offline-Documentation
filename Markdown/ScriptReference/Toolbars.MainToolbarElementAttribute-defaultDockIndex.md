---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.MainToolbarElementAttribute-defaultDockIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.MainToolbarElementAttribute-defaultDockIndex.html"
source_sha256: 019b3409f05acf5b10431b823fa47ed2bc4e258ea6fbc34578ba846e888994bd
---

# [MainToolbarElementAttribute](Toolbars.MainToolbarElementAttribute.md).defaultDockIndex

## Declaration

```csharp
public int defaultDockIndex;
```

### Description

Specify the order in which custom elements are docked in the main toolbar.

The left and middle docks place lower index elements further left than a higher index element. The right dock places lower index element further right than a higher index element. Unity reserves indices of less than or equal to 100 for built-in elements.
