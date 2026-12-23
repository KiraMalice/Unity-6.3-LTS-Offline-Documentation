---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMask.html"
source_sha256: bed71171086e5fce6d929dc7c9a3c39a4d5326974ef3dd2fc9d3650c21683ea9
---

# PhysicsMask

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A 64-bit mask, effectively 64 flags. The default enumerator will iterate all the bits that are set (1).

### Static Properties

| Property | Description |
| --- | --- |
| [All](LowLevelPhysics2D.PhysicsMask.All.md) | All 64 bits set (1) in the PhysicsMask. |
| [None](LowLevelPhysics2D.PhysicsMask.None.md) | No bits set in the PhysicsMask, effectively zero. |
| [One](LowLevelPhysics2D.PhysicsMask.One.md) | Bit #0 set (1) in the PhysicsMask. The remaining bits are reset (0). |

### Properties

| Property | Description |
| --- | --- |
| [bitMask](LowLevelPhysics2D.PhysicsMask-bitMask.md) | A 64-bit mask, effectively 64 flags. |
| [resetBits](LowLevelPhysics2D.PhysicsMask-resetBits.md) | Gets an enumerable group of bits that are currently reset (0). The bits are returned in ascending bit-index order. This uses ResetBitIterator. |
| [setBits](LowLevelPhysics2D.PhysicsMask-setBits.md) | Gets an enumerable group of bits that are currently set (1). The bits are returned in ascending bit-index order. This uses SetBitIterator. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsMask](LowLevelPhysics2D.PhysicsMask-ctor.md) | Create a PhysicsMask by specifying multiple bits to set (1). |

### Public Methods

| Method | Description |
| --- | --- |
| [AreAnyBitsSet](LowLevelPhysics2D.PhysicsMask.AreAnyBitsSet.md) | Checks if any of the provided PhysicsMask set bits are also set in this PhysicsMask. |
| [AreBitsSet](LowLevelPhysics2D.PhysicsMask.AreBitsSet.md) | Checks if all the provided PhysicsMask set bits are also set in this PhysicsMask. |
| [IsBitSet](LowLevelPhysics2D.PhysicsMask.IsBitSet.md) | Is the specified bit set. |
| [ResetBit](LowLevelPhysics2D.PhysicsMask.ResetBit.md) | Reset (0) the specified bit. |
| [SetBit](LowLevelPhysics2D.PhysicsMask.SetBit.md) | Set (1) the specified bit. |
| [ToLayerMask](LowLevelPhysics2D.PhysicsMask.ToLayerMask.md) | Convert the lower 32-bits of the 64-bit mask to the 32-bit UnityEngine.LayerMask. A UnityEngine.LayerMask is only 32-bits wide so the upper 32-bits of the PhysicsMask will be ignored. |
