# ZUNITY — Vegan Nut Milk Brand Website

## Project Overview

**Brand:** ZUNITY  
**Sub-brand / Product Line:** Sữa Hạt Thuần Chay Biết Ơn  
**Product:** Sữa hạt thuần chay (Plant-based / Vegan Nut Milk)  
**Location:** Buôn Ma Thuột, Đắk Lắk, Việt Nam  
**Facebook:** https://www.facebook.com/profile.php?id=61562409644681  
**Goal:** Landing page / giới thiệu sản phẩm — gây ấn tượng mạnh, truyền tải giá trị thương hiệu, thúc đẩy chuyển đổi.

---

## Company Information

| Field           | Value                                                        |
|-----------------|--------------------------------------------------------------|
| Thương hiệu     | ZUNITY                                                       |
| Dòng sản phẩm   | Sữa Hạt Thuần Chay Biết Ơn                                   |
| Trụ sở          | Buôn Ma Thuột, Đắk Lắk, Việt Nam                             |
| Lĩnh vực        | Thực phẩm & Đồ uống — Plant-based / Vegan                    |
| Kênh bán hàng   | Facebook (hiện tại), website (đang xây dựng)                 |
| Triết lý        | "Biết Ơn" — sản phẩm được làm với lòng biết ơn thiên nhiên  |

> **Lưu ý:** Thông tin công ty sẽ được bổ sung thêm khi có. Placeholder có thể dùng tên "Sữa Hạt Thuần Chay Biết Ơn" cho các section Brand Story.

---

## Brand Identity

| Attribute       | Value                                                                 |
|-----------------|-----------------------------------------------------------------------|
| Tagline (gợi ý) | "Biết Ơn Từng Giọt" / "Pure. Plant. Grateful." / "Thuần chay. Thuần tâm." |
| Personality     | Hiện đại, tự tin, tươi trẻ, thuần khiết, biết ơn, bền vững           |
| Tone of voice   | Ngắn gọn, mạnh mẽ, truyền cảm hứng — không dài dòng                  |
| Audience        | Millennials & Gen Z quan tâm sức khỏe, lối sống plant-based          |
| Origin story    | Sản phẩm từ vùng Tây Nguyên — gắn với đất, với thiên nhiên           |

---

## Design System

### Visual Style
- **Tham khảo:** chainzoku.io — bold sections, color blocks, typography-first layout
- **Tinh chỉnh cho ZUNITY:** giữ sự táo bạo nhưng bổ sung cảm giác cao cấp, thuần khiết (clean), không gaming — hướng premium food brand

### Color Palette

```
--color-bg-dark:     #0D0D0D   /* Nền chính — đen mềm */
--color-bg-section:  #111111   /* Section nền */
--color-accent-1:    #D4FF4F   /* Lime/neon green — màu chủ đạo, CTA, highlight */
--color-accent-2:    #FF4D3B   /* Đỏ san hô — điểm nhấn năng lượng */
--color-accent-3:    #F5F0E8   /* Trắng kem — text chính trên nền tối */
--color-block-1:     #1A1A2E   /* Tím đậm — section alternating */
--color-block-2:     #FF4D3B   /* Đỏ — section highlight */
--color-block-3:     #D4FF4F   /* Lime — section CTA */
```

> Mỗi section lớn có thể đổi background color block (như chainzoku.io), tạo nhịp điệu thị giác.

### Typography

```
Font Display (headings):  "Cabinet Grotesk" hoặc "Satoshi" (Bold/Black weight)
Font Body:                "Inter" hoặc "DM Sans" (Regular/Medium)
```

| Element        | Size (desktop) | Weight | Style                    |
|----------------|----------------|--------|--------------------------|
| Hero heading   | 80–120px       | Black  | Uppercase, tight leading |
| Section title  | 48–64px        | Bold   | Mixed case               |
| Body text      | 16–18px        | Regular| Generous line-height     |
| Label / tag    | 12–14px        | Medium | Uppercase, letter-spacing|

### Spacing & Layout
- Full-width sections, không có container nhỏ hẹp giữa trang
- Padding section: `120px` top/bottom (desktop), `64px` (mobile)
- Asymmetric grid: text và visual không luôn căn giữa — lệch trái/phải tạo sự động
- Tận dụng khoảng trắng táo bạo (oversized whitespace)

### UI Components
- **Buttons:** Bo tròn hoàn toàn (pill), hoặc square với border offset effect
- **Images/Illustrations:** Product shots nổi bật, có thể dùng cut-out trên nền màu
- **Dividers:** Màu sắc khối (color block) thay vì đường kẻ mỏng
- **Hover effects:** Nhẹ nhàng, transform + color shift — không quá flashy

---

## Animation Rules (BẮT BUỘC)

> **Quy tắc cứng:** Mọi section PHẢI có scroll-triggered animation. Không có section nào hiển thị tĩnh.

### Thư viện
- **Framer Motion** (nếu dùng Next.js/React) — ưu tiên
- **GSAP + ScrollTrigger** (nếu cần animation phức tạp hơn)
- **Intersection Observer API** (fallback thuần CSS nếu cần)

### Pattern chuẩn cho mỗi section

```tsx
// Wrapper component tái sử dụng
<motion.div
  initial={{ opacity: 0, y: 40 }}
  whileInView={{ opacity: 1, y: 0 }}
  transition={{ duration: 0.7, ease: "easeOut" }}
  viewport={{ once: true, margin: "-100px" }}
>
```

### Animation theo loại element

| Element                | Animation                                      | Delay       |
|------------------------|------------------------------------------------|-------------|
| Section heading        | Fade up (`y: 40 → 0`) + opacity               | 0ms         |
| Sub-heading / body     | Fade up (`y: 30 → 0`) + opacity               | 100ms       |
| CTA button             | Fade up + slight scale (`scale: 0.95 → 1`)    | 200ms       |
| Product cards (grid)   | Stagger fade up, mỗi card delay +80ms         | 0–320ms     |
| Ingredient icons       | Stagger fade in từ trái sang phải             | 0–400ms     |
| Benefit cards          | Stagger slide từ dưới lên                     | 0–240ms     |
| Testimonial quotes     | Fade in + slight scale                        | 0ms         |
| FAQ accordion items    | Stagger fade down                             | 0–200ms     |
| Stats / numbers        | Count-up animation khi vào viewport           | 0ms         |
| Hero heading           | Split text animation (word by word)           | staggered   |
| Color block sections   | Clip-path hoặc wipe reveal từ trái/phải       | 0ms         |

### Quy tắc animation bổ sung
- `viewport={{ once: true }}` — animation chỉ chạy 1 lần khi scroll vào, không replay
- `margin: "-100px"` — trigger sớm hơn 100px trước khi element vào viewport
- Duration tối đa: `0.8s` — nhanh, không kéo lê
- Easing: `easeOut` hoặc `[0.25, 0.1, 0.25, 1]` cubic-bezier — không dùng `linear`
- Không dùng animation `bounce` hoặc `elastic` — giữ cảm giác premium
- Parallax nhẹ cho hero background: `y` offset theo scroll speed 0.3x

---

## Site Structure

```
/                   → Landing Page (single-page scroll)
├── #hero           → Hero section — big claim + product visual
├── #story          → Câu chuyện thương hiệu / Triết lý
├── #products       → Sản phẩm (các dòng sữa hạt)
├── #ingredients    → Thành phần — nguyên liệu thuần chay
├── #why-zunity     → Lý do chọn ZUNITY (benefits)
├── #testimonials   → Đánh giá khách hàng
├── #faq            → FAQ
└── #cta            → Mua ngay / Liên hệ / Đăng ký
```

---

## Section Breakdown

### 1. Hero
- Nền: `#0D0D0D`
- Heading lớn 100px+: tên thương hiệu hoặc tagline
- Sub-heading ngắn (1 dòng)
- CTA button nổi bật (lime accent)
- Product image/3D mockup chiếm ½ viewport

### 2. Brand Story / "Biết Ơn Từng Giọt"
- Color block: `#1A1A2E` (tím đậm)
- Layout 2 cột: text trái, visual/số liệu phải
- Kể câu chuyện về nguồn gốc từ Tây Nguyên (Buôn Ma Thuột, Đắk Lắk)
- Triết lý "Biết Ơn" — biết ơn thiên nhiên, biết ơn cơ thể
- Ngắn gọn, 3–4 dòng văn bản + 3 icon stat

### 3. Product Line
- Nền: `#111111`
- Grid 3–4 sản phẩm, hover reveal thông tin
- Mỗi thẻ sản phẩm: ảnh cut-out + tên + flavor note

### 4. Ingredients / "Thuần từ Tự Nhiên"
- Color block: `#FF4D3B` (đỏ) — section năng lượng
- Danh sách thành phần dạng visual: icon + tên hạt
- Không có chất bảo quản, không đường tinh luyện, v.v.

### 5. Why ZUNITY (Benefits)
- Nền: `#0D0D0D`
- 3–4 benefit card theo chiều ngang
- Icon tối giản + tiêu đề ngắn + mô tả 1 dòng

### 6. Testimonials
- Color block: `#D4FF4F` (lime) — section tươi sáng
- Text màu tối trên nền sáng (đảo ngược color scheme)
- 2–3 quote nổi bật

### 7. FAQ
- Nền: `#111111`
- Accordion-style, typography lớn cho câu hỏi
- Tham khảo section FAQ trong chainzoku.io

### 8. CTA / Footer
- Nền: `#0D0D0D`
- Heading lớn kêu gọi hành động
- Button + form đăng ký email (nếu có)
- Nav links, social, copyright

---

## Tech Stack (Đề xuất)

```
Framework:    Next.js 14+ (App Router) hoặc Astro (nếu static)
Styling:      Tailwind CSS v3+
Animations:   Framer Motion (scroll-triggered) hoặc GSAP
Fonts:        Google Fonts / Fontshare (Cabinet Grotesk, Satoshi)
Icons:        Lucide React hoặc custom SVG
Images:       next/image với WebP optimization
Deployment:   Vercel
```

---

## Code Conventions

- **Component naming:** PascalCase, 1 file per component
- **File structure:**
  ```
  src/
  ├── app/
  │   └── page.tsx          # Main landing page
  ├── components/
  │   ├── sections/         # Hero, Products, FAQ, etc.
  │   └── ui/               # Button, Card, Badge, etc.
  ├── styles/
  │   └── globals.css       # CSS variables + base styles
  └── lib/
      └── data.ts           # Static content / copy
  ```
- Tách nội dung (copy, data) ra file riêng — không hardcode trong JSX
- Mobile-first responsive: thiết kế mobile trước, scale up lên desktop
- Accessibility: semantic HTML, alt text cho ảnh, contrast ratio tối thiểu AA

---

## Content Guidelines (Copy)

- **Ngôn ngữ:** Tiếng Việt là chính, có thể mix tiếng Anh cho headings/labels (style thương hiệu)
- **Tone:** Tự tin, không hoa mỹ, không dùng "chúng tôi tự hào..." — nói thẳng vào lợi ích
- **Headings:** Ngắn, mạnh, tối đa 6 từ nếu có thể
- **Body text:** Đoạn văn tối đa 3 dòng, ưu tiên bullet/số liệu

---

## What to Avoid

- Không dùng màu xanh lá "organic cliché" (#4CAF50 style) — ZUNITY là premium, không rustic
- Không dùng nhiều hình minh họa dạng tay vẽ/kawaii
- Không có carousel/slider tự động
- Không có stock photo người mỉm cười cầm ly sữa
- Không có gradient rẻ tiền (rainbow gradient)
- Không có shadow box mặc định của Bootstrap

---

## Development Notes

- Ưu tiên performance: Lighthouse score ≥ 90 trên mobile
- Font loading: `font-display: swap`, preload heading font
- Images: lazy load tất cả below-the-fold
- SEO: meta tags, OG image, structured data cho product
