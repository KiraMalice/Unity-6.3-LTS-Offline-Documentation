---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.NewDirectByteBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.NewDirectByteBuffer.html"
source_sha256: bb1ca3ed1cb0005db01f67c37be6b627f89d2a0fa893a59d89ae4874922849d4
---

# [AndroidJNI](AndroidJNI.md).NewDirectByteBuffer

## Declaration

```csharp
public static IntPtr NewDirectByteBuffer(byte* buffer,
long capacity);
```

### Description

Allocates and returns a direct java.nio.ByteBuffer referring to the block of memory starting at the memory address address and extending capacity bytes.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)

---

## Declaration

```csharp
public static IntPtr NewDirectByteBuffer(NativeArray<byte> buffer);
```

## Declaration

```csharp
public static IntPtr NewDirectByteBuffer(NativeArray<sbyte> buffer);
```

### Description

Allocates and returns a direct java.nio.ByteBuffer referring to the same block of memory as the given NativeArray.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
