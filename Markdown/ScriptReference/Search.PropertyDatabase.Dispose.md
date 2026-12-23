---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabase.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabase.Dispose.html"
source_sha256: 6835563c2c74c8f2a4e6493cc157f634de3b44373d94ec4afcf430f5b4e5943b
---

# [PropertyDatabase](Search.PropertyDatabase.md).Dispose

## Declaration

```csharp
public void Dispose();
```

### Description

Dispose of the resources used by this [PropertyDatabase](Search.PropertyDatabase.md).

You should try to always call dispose when you no longer need the [PropertyDatabase](Search.PropertyDatabase.md). Even if it is recommended to keep the [PropertyDatabase](Search.PropertyDatabase.md) alive as much as possible and use the [views](Search.IPropertyDatabaseView.md) when accessing it, calling dispose will make sure that the lock that prevents multiple openings on the same file will be removed properly. It also helps removing pressure on the C# garbage collection by preventing the finalizer from being called.
