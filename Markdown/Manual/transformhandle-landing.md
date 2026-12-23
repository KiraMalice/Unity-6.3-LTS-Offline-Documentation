---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/transformhandle-landing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/transformhandle-landing.html"
source_sha256: a598fe8c49780e1ac7d1bf4aa4cc5c5513131ee8191943fa64ad56851afca8e2
---

# Using unmanaged API for transform operations

The [`TransformHandle`](../ScriptReference/TransformHandle.md) API is an alternative to the [`Transform`](../ScriptReference/Transform.md) API. Unlike the `Transform` component (a managed class), `TransformHandle` is an unmanaged `struct`, which makes it fully compatible with the [Burst](http://docs.unity3d.com/Packages/com.unity.burst@latest) compiler.

| **Page** | **Description** |
| --- | --- |
| [Introduction to TransformHandle API](class-TransformHandle.md) | Introduction to the [`TransformHandle`](../ScriptReference/TransformHandle.md) API and the key differences from the [`Transform`](../ScriptReference/Transform.md) API. |
| [TransformHandle API code examples](transformhandle-examples.md) | Code examples that demonstrate the difference between `Transform` and `TransformHandle` API. |

## Additional resources

- [Introduction to transforms](class-Transform.md)
