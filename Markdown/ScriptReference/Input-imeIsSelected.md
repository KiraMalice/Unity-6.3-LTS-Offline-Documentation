---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-imeIsSelected.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-imeIsSelected.html"
source_sha256: 44521817cd44059a4d5981cfedfac3c0469066bac447e5eafd48c77e98ea9473
---

# [Input](Input.md).imeIsSelected

## Declaration

```csharp
public static bool imeIsSelected;
```

### Description

Does the user have an IME keyboard input source selected?

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
This returns true if the users keyboard is currently configured for IME input, and false otherwise.
Since users of asian languages can typically turn IME conversion on or off using a keystroke, it is useful
to provide some visual indication of IME being enabled. This can be done by checking [Input.imeIsSelected](Input-imeIsSelected.md).
