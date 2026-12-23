---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/job-system-thread-safe-types.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/job-system-thread-safe-types.html"
source_sha256: 4d4ace01203c14fd7718660553ad49480c4d0a6dfbec30c89fd89a69cea09c15
---

# Thread safe types

The job system works best when you use it with the [Burst compiler](https://docs.unity3d.com/Packages/com.unity.burst@latest/). Because Burst doesn’t support managed objects, you need to use unmanaged types to access the data in jobs. You can do this with [blittable types](https://learn.microsoft.com/en-us/dotnet/framework/interop/blittable-and-non-blittable-types), or use Unity’s built-in [`NativeContainer`](../ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeContainerAttribute.md) objects.

| **Topic** | **Description** |
| --- | --- |
| [Introduction to NativeContainer](job-system-native-container.md) | Understand Unity’s custom thread-safe type, `NativeContainer`. |
| [Implement a custom NativeContainer](job-system-custom-nativecontainer.md) | Implement custom native containers. |
| [Copying NativeContainer structures](job-system-copy-nativecontainer.md) | Copy and reference multiple native containers. |
| [Custom NativeContainer example](job-system-custom-nativecontainer-example.md) | Use a real world custom NativeContainer example. |

## Additional resources

- [Burst compiler](https://docs.unity3d.com/Packages/com.unity.burst@latest/)
- [Collections](https://docs.unity3d.com/Packages/com.unity.collections@latest)
