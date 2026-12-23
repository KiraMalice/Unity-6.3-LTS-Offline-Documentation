---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BindingContext-dataSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BindingContext-dataSource.html"
source_sha256: f61825cfa1871b2e395fe1368d654b2adc91978b4bc7f3d22bdd8181e08d5230
---

# [BindingContext](UIElements.BindingContext.md).dataSource

## Declaration

```csharp
public object dataSource;
```

### Description

The data source that was resolved for a given binding.

If a [Binding](UIElements.Binding.md) implements the [IDataSourceProvider](UIElements.IDataSourceProvider.md) interface and provides its own data source, it will automatically be used as the
resolved data source; otherwise the data source will be resolved to the first valid data source on the target
element or its ancestors. This value can be `null`.
