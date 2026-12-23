---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Button-iconOnlyUssClassName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Button-iconOnlyUssClassName.html"
source_sha256: 65bf6d39ff3fdd84b37c0a1032318e2ffbf3a06e32bcda8f2bf0db3f70edcf49
---

# [Button](UIElements.Button.md).iconOnlyUssClassName

## Declaration

```csharp
public static string iconOnlyUssClassName;
```

### Description

The USS class name for Button elements with an icon only, no text.

Unity adds this USS class to an instance of the Button element if the instance's
[Button.iconImage](UIElements.Button-iconImage.md) property contains a valid Texture and no text is set. Any styling applied to
this class affects every button with an icon located beside, or below the stylesheet in the visual tree.
