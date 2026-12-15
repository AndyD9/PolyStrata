#pragma once
#include "strata/gpu/metal.hpp"
#include <cstdint>
#include <string>
namespace strata::kernels {
struct MmvqIds;
// Run all picks, but choose the K1 reduction width for one independent sequence.
bool native_mmvq_ids(int type, const MmvqIds& a, int count, int ni, int no, void* stream, int picks_per_seq);
}
namespace strata::poly::metal_detail {
struct QArgs {
    const void* p[24]{};
    uint64_t stride=0,xstride=0,ystride=0,offset=0;
    int ni=0,no=0,rows=0,count=0,every=1,kind=0;
};
static_assert(sizeof(QArgs)==248);

void qrun(const std::string&,const QArgs&,void*,gpu::metal::Grid,size_t=0);
const char* quant_name(int);
/// The GPU is Apple10 (M5 family), probed once (honors hw_topo test override).
bool is_apple10();
/// Active Apple10 16-row decode tile mode (0=off, 1=large-matrix auto/1, 2=all).
int metal_mulr16_mode();
/// GPU expert deduplication table size (256 on >=16 GPU cores or Apple10 under autotune, 64 elsewhere).
int metal_dedup_max_count() noexcept;
/// Mmq::quantize() keeps rows of `cols` values in fp16 and Mmq::mul() multiplies them on the matrix units (mm.metal):
/// with --metal-optimize, where matmul2d compiles (Metal 4) and cols is whole 64-value steps.  Else q8_1 rows and
/// poly_mul, as before.
bool mm_rows(int64_t cols);
bool mm_gemm_ready();
enum class GemmPrec : int { F32 = 0, F16 = 1, F16_BF16 = 2, BF16 = 3 };
/// y (m rows of n floats) = a (m rows of k values) times b (n rows of k values) by matmul2d, fp32/fp16/bf16 rows where
/// they lie (mm.metal's poly_gemm).  False when the matrix units are not there (as mm_rows()): nothing is queued.
bool mm_gemm(const void* a,const void* b,float* y,int m,int n,int k,bool f32,void* stream);
bool mm_gemm_ex(const void* a,const void* b,float* y,int m,int n,int k,GemmPrec prec,void* stream);
void to_half(const float* x,void* out_h,int64_t cols,int64_t ld,int64_t rows,void* stream);
/// Off: q8_1 rows and poly_mul even where mm_rows() could hold (STRATA_METAL_MM=0 sets it at start), for tests and
/// comparisons.
void allow_mm_rows(bool on);
/// mm.metal's tile as "rows,outputs,values,simdgroups" (an instance mm.metal has); null: the default.  For benchmarks.
void set_mm_tile(const char* tile);
/// Test hook: mode -1 = env default, 0 = off, 1 = on; force_non_a10 bypasses is_apple10() / use_gemm_64() guard.
void set_gemm_auto_tile_mode(int mode, bool force_non_a10 = false);
/// Test hook: mode -1 = env default, 0 = off, 1 = on.
void set_mm_16x32_mode(int mode);
/// Test hook: parse an MM tile string ("TM,TN,TK,SG" or "TMxTNxTKxSG") using the same validator as STRATA_METAL_MM_TILE*.
bool parse_mm_tile_str(const char* s, int& tm, int& tn, int& tk, int& sg);
/// Test hook: mode -1 = env default, 0 = off, 1 = on for STRATA_METAL_DQ_CACHE_I8.
void set_dq_cache_i8_enabled_for_test(int mode);
/// Shared bounded scratch (<= 64 MiB) for Metal dequant / INT8 prefill paths.
void* dq_store_ensure(size_t bytes);
size_t dq_store_max_bytes() noexcept;
/// Read-only diagnostics for DqStore geometric power-of-2 capacity and retired-slab bytes.
size_t dq_store_cap_bytes() noexcept;
size_t dq_store_retired_bytes() noexcept;
/// Diagnostics for layer-local dense FP16 / INT8 dequant cache tests.
struct DqCacheStats {
    uint64_t hits = 0;
    uint64_t misses = 0;
    size_t arena_bytes = 0;
    size_t used_bytes = 0;
    bool active = false;
    bool i8_enabled = true;
};
DqCacheStats dq_cache_stats();
void dq_cache_reset_stats();
void prewarm_gdn_mpp();
void prewarm_qsa_mpp();
}
