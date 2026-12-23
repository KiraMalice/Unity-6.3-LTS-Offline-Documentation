---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/layermask-add.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/layermask-add.html"
source_sha256: 80eb713b21a5d31cbebfbd8f944f38481e96110781e58fcf1ec3f913689430d4
---

# Add a layer to a layerMask

To add a layer to a layermask, use the [logical OR operator](https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/operators/bitwise-and-shift-operators#logical-or-operator-) on the original layermask and the layer to add.

```
originalLayerMask |= (1 << layerToAdd);
```

## Additional resources

- [Set a layermask](layermask-set.md)
- [Remove a layer from a layermask](layermask-remove.md)
