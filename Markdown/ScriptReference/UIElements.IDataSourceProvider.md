---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IDataSourceProvider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IDataSourceProvider.html"
source_sha256: 0df02f2041845da3aff84ef25c6eba54a9070e2e13b9cd6666e65b89609f1c63
---

# IDataSourceProvider

interface in
UnityEngine.UIElements

## Declaration

```csharp

```

### Description

Binding types deriving from [Binding](UIElements.Binding.md) can implement this interface to gain
an additional layer of data source and data source path. These will be used by the binding system
to compute the final [BindingContext.dataSource](UIElements.BindingContext-dataSource.md) and [BindingContext.dataSourcePath](UIElements.BindingContext-dataSourcePath.md) that
will be passed to the [BindingContext](UIElements.BindingContext.md) during the binding update.

This dataSource and dataSourcePath will only affect the binding itself and not the
hierarchy.

### Properties

| Property | Description |
| --- | --- |
| [dataSource](UIElements.IDataSourceProvider-dataSource.md) | Data source object that is local to the binding object. |
| [dataSourcePath](UIElements.IDataSourceProvider-dataSourcePath.md) | Data source path that is local to the binding object. |
