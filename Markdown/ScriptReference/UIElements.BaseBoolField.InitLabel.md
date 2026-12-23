---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseBoolField.InitLabel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseBoolField.InitLabel.html"
source_sha256: 9228284a33df79bc491195bd393aca794c6a1c591ca01aa00426b0aa61f9dfc0
---

# [BaseBoolField](UIElements.BaseBoolField.md).InitLabel

## Declaration

```csharp
protected void InitLabel();
```

### Description

Initializes the Label element whenever the [BaseBoolField.text](UIElements.BaseBoolField-text.md) property changes.

Override this method to modify the Label after its creation.
You must call the base implementation of this method before trying to access to m\_Label property in your own implementation.
