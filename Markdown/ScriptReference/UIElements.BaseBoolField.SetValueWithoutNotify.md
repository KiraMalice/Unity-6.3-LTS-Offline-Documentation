---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseBoolField.SetValueWithoutNotify.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseBoolField.SetValueWithoutNotify.html"
source_sha256: bfaab6005e09d30d1cdb45c4ded87e88bed181b9a47e91f5d2c312a33d9bd050
---

# [BaseBoolField](UIElements.BaseBoolField.md).SetValueWithoutNotify

## Declaration

```csharp
public void SetValueWithoutNotify(bool newValue);
```

### Description

Sets the value of the [BaseBoolField](UIElements.BaseBoolField.md), but does not notify the rest of the hierarchy of the change.

This method is useful when you want to change the control's value without triggering events. For example, you can use it when you initialize UI
to avoid triggering unnecessary events, and to prevent situations where changing the value of one control triggers an event that tries to update
another control that hasn't been initialized, and may not exist yet.  
  
 This method is also useful for preventing circular updates. Let's say you link two controls so they always have the same value. When a user changes
the value of the first control, it fires an event to update the value of the second control. If you update the second control's value "normally,"
as though a user changed it, it will fire another event to update the first control's value, which will fire an event to update the second control's
value again, and so on. If one control update's the other's value using SetValueWithoutNotify, the update does not trigger an event, which prevents
the circular update loop.
