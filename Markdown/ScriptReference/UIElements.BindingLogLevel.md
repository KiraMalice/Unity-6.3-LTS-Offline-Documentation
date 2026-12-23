---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BindingLogLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BindingLogLevel.html"
source_sha256: 2b6499d06e687fcd78e2e525772be9cbc4fc10e27122bd3b411583529ea41ac2
---

# BindingLogLevel

enumeration

## Declaration

```csharp

```

### Description

Options to change the log level for warnings that occur during the update of data bindings.

This option can be changed using [Binding.SetGlobalLogLevel](UIElements.Binding.SetGlobalLogLevel.md) or [Binding.SetPanelLogLevel](UIElements.Binding.SetPanelLogLevel.md).
Changing the global level won't change the log level of a panel if it already has an override.

### Properties

| Property | Description |
| --- | --- |
| [None](UIElements.BindingLogLevel.None.md) | Never log warnings. |
| [Once](UIElements.BindingLogLevel.Once.md) | Log warnings only once when the result of the binding changes. |
| [All](UIElements.BindingLogLevel.All.md) | Log warnings to the console when a binding is updated. |
