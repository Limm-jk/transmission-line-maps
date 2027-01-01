# 345kV 송전선로 선하지 위성·지적 지도 뷰어 (GitHub Pages)

실제 위성사진(Esri World Imagery) 위에 345kV 송전선로 중심선, 철탑, 기존 선하지(±15.5m), 추가보상 4.6m 띠(±15.5~20.1m), 지적 폴리곤 및 2차 필터링 결과를 시각화한 정적 웹 호스팅 저장소입니다. *(개인정보 비포함 — 공공 지적·용도·소유구분 정보만 포함)*

## 라이브 URL
- **통합 뷰어 (노선 탭 전환)**: https://limm-jk.github.io/transmission-line-maps/
- **345kV 고령~청도(달성)**: https://limm-jk.github.io/transmission-line-maps/maps/goryeong-cheongdo.html
- **345kV 서대구~지천(칠곡)**: https://limm-jk.github.io/transmission-line-maps/maps/seodaegu-jicheon.html

## 신규 노선 지속 추가(원클릭 배포)
```bash
python3 publish_map.py \
  --id <url-slug> \
  --name "345kV <노선명>" \
  --way-id <OSM_WAY_ID> \
  --km <연장km> \
  --valid <유효필지수> \
  --s-grade <S등급수> \
  --total-manwon <총추정만원> \
  --html /path/to/generated_map.html
```
푸시 후 약 20~40초 내 GitHub Pages에 자동 반영되며 `index.html` 상단 탭에 자동 추가됩니다.
