---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D-callbacksOnDisable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D-callbacksOnDisable.html"
source_sha256: 079468063d33a6e001ecfbf368c4aacf10521ff4c814708006b11d06d375b2c6
---

# [Physics2D](Physics2D.md).callbacksOnDisable

## Declaration

```csharp
public static bool callbacksOnDisable;
```

### Description

Use this to control whether or not the appropriate OnCollisionExit2D or OnTriggerExit2D callbacks should be called when a [Collider2D](Collider2D.md) is disabled.

If the [Collider2D](Collider2D.md) being disabled has at least a single contact with another [Collider2D](Collider2D.md) then with this property set to true, a callback would be produced. With the property set to false, no callback would be produced.  
  
 Only "OnCollisionExit2D" or "OnTriggerExit2D" will be called by disabling a [Collider2D](Collider2D.md).
