# 0001 - Matrix-Vector Dot Product

Bu çalışma, temel lineer cebir operasyonlarından biri olan **Matris-Vektör Nokta Çarpımı** işleminin Python ile manuel (sıfırdan) gerçeklenmesini içerir.

## Problem Tanımı
Bir $A$ matrisi ve bir $b$ vektörü verildiğinde, her iki yapının boyutları uyumluysa (Matrisin sütun sayısı = Vektörün satır sayısı), sonuç bir vektör ($C$) olarak döner.



### Matematiksel Formül
Her bir satır için işlem şu şekildedir:
$$C_i = \sum_{j=1}^{n} A_{ij} \cdot b_j$$

## Kodun Çalışma Mantığı
1. **Boyut Kontrolü:** Matrisin sütun sayısı ile vektörün eleman sayısı karşılaştırılır. Eğer eşit değillerse işlem yapılamaz ve `-1` döner.
2. **Döngüsel Çarpım:** - Dış döngü matrisin her bir satırını gezer.
   - İç döngü o satırdaki her bir elemanı, vektörün karşılık gelen elemanıyla çarpar ve toplar.
3. **Sonuç:** Elde edilen toplamlar bir listede birleştirilerek döndürülür.

## Kullanılan Teknolojiler
* **Python**: Temel programlama dili.
* **PyTorch**: Tensör yapıları için temel kütüphane (Gelecek geliştirmeler için dahil edildi).

## Örnek Kullanım
```python
a = [[1, 2], [3, 4]]
b = [5, 6]

# Sonuç: [17, 39] -> (1*5 + 2*6) ve (3*5 + 4*6)
