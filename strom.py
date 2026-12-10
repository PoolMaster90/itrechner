def stromkosten_cent(leistung_w, stunden_pro_tag, tage, cent_pro_kwh):
    if leistung_w < 0 or stunden_pro_tag < 0 or tage < 0 or cent_pro_kwh < 0:
        return -1

    if stunden_pro_tag > 24:
        return -1

    kosten = leistung_w * stunden_pro_tag * tage * cent_pro_kwh / 1000

    return int(kosten + 0.5)