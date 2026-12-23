---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.PlistElement.Index_operator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.PlistElement.Index_operator.html"
source_sha256: 65b33f8a11737de5e8be3b290eef4832c3282df36225bb63a807548b8fbca748
---

# [PlistElement](iOS.Xcode.PlistElement.md).this[string]

## Declaration

```csharp
public iOS.Xcode.PlistElement this[string];
```

### Description

Convenience method to access properties of a dictionary element.

The method is roughly equivalent to `(el.AsDict[key]`. If the element is not a dictionary, an exception is thrown.
