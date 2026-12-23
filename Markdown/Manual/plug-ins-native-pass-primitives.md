---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/plug-ins-native-pass-primitives.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/plug-ins-native-pass-primitives.html"
source_sha256: af5e9185d8feb93e406de0f554884188114c04b782570fdb8f4aa31c924ecaaf
---

# Match primitive types between C# and native code

Primitive types are small value types that the runtime copies to the stack or a CPU register when you use them as function parameters or return values. You don’t need to pin or otherwise manage the lifespan of primitive types when you call unmanaged functions.

C# has different names for many primitive types compared to C and other languages. For a full list of the unmanaged C types that correspond to managed C# types, refer to [Platform invoke data types](https://learn.microsoft.com/en-us/dotnet/framework/interop/marshalling-data-with-platform-invoke#platform-invoke-data-types) (Microsoft).

The following table shows the C type that some common C# types marshal to by default:

| **C# base type** | **C# alias name** | **Unmanaged C type** |
| --- | --- | --- |
| `System.Int32` | `int` | `int32_t` |
| `System.Single` | `float` | `float` |
| `System.Char` | `char` | `char` |
| `System.Boolean` | `bool` | `int32_t` |
| `System.Byte` | `byte` | `unsigned char` |

Default marshalling is a starting point, not a guarantee. It can vary by platform and by context, such as whether the value is a parameter, a return value, or a struct field. For example, `System.Boolean` marshals to a 4-byte value by default, and `System.Char` marshals according to the `CharSet` of the call. To control the exact representation when the default isn’t what you need, use [`MarshalAsAttribute`](https://learn.microsoft.com/en-us/dotnet/api/system.runtime.interopservices.marshalasattribute) (Microsoft).

## Use fixed-width types in unmanaged code

Use fixed-width C types, such as `int32_t` from `<stdint.h>`, in your unmanaged code rather than `int` or `long`. The size of `long` in particular varies by platform: it’s 32-bit on Windows but 64-bit on most other desktop and mobile platforms. If the managed and unmanaged code disagree about the size of a type, the data is corrupted.

## Additional resources

- [Pass data between managed and unmanaged code](plug-ins-native-pass-data.md)
- [Structures, classes, and unions](plug-ins-native-pass-types.md)
- [Call unmanaged functions from managed code](plug-ins-native-invoke-unmanaged.md)
