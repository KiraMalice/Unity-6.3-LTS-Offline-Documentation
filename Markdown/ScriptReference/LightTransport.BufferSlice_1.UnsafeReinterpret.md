---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.BufferSlice_1.UnsafeReinterpret.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.BufferSlice_1.UnsafeReinterpret.html"
source_sha256: be401c2fdf6d5798dd48757e20292a78b1e6b7f6a04a577dfe6159e49cf4c9da
---

# [BufferSlice<T0>](LightTransport.BufferSlice_1.md).UnsafeReinterpret

## Declaration

```csharp
public BufferSlice<U> UnsafeReinterpret();
```

### Returns

**BufferSlice<U>**
An alias of the same slice, but reinterpreted as the target type.

### Description

Reinterpret the slice as having a different data type (type punning), but does not check if the reinterpret is valid.

Performs unchecked reinterpretation of the buffer slice to view the same memory as a different type. This method skips all validation and should only be used when you are certain the reinterpretation is valid.  
  
**Use Cases:**

- Performance-critical code where validation overhead is unacceptable.
- Advanced scenarios where you need to bypass safety checks.
- Custom type layouts that don't follow standard alignment rules.

**Warning:** This method can lead to undefined behavior, memory corruption, or crashes if used incorrectly. Prefer SafeReinterpret unless you have specific performance requirements.  
  
Additional resources: SafeReinterpret for validated reinterpretation.

```csharp
// Performance-critical reinterpretation
var floatSlice = new BufferSlice<float>(buffer, 0);

// Unsafe reinterpret for maximum performance
// WARNING: No validation - ensure this is safe!
var byteSlice = floatSlice.UnsafeReinterpret<byte>();

// Use with caution - misaligned access could crash
var intSlice = floatSlice.UnsafeReinterpret<int>(); // OK: same size
var doubleSlice = floatSlice.UnsafeReinterpret<double>(); // DANGEROUS: different size
```
