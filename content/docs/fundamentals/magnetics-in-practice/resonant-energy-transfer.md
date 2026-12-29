---
title: "Resonant Energy Transfer"
weight: 35
review:
  status: in-progress
  method: [source-checked, calculated]
  notes: "Written with the model and checked by it. No bench measurements. Safety content: still needs approval by a working engineer."
  date: "2026-12-29"
---
{{< katex >}}{{< /katex >}}

# Resonant Energy Transfer

An inductor and a capacitor can pass the same energy back and forth many times, and lose only a little each time. In [Leakage, Stray Capacitance & Ringing]({{< relref "leakage-and-ringing" >}}) that is a nuisance to damp. Here it is put to work: to switch transistors with very little loss, and to send power across an air gap.

## The Energy Swap

{{< circuit caption="Energy in an LC tank ringing down with Q = 10, over two cycles. Solid: capacitor. Dashed: inductor. Thin: the total. Calculated." >}}
<svg viewBox="0 0 530 235" width="530" height="235" role="img" aria-label="Energy swapping between a capacitor and an inductor while the total falls" style="max-width:100%;height:auto">
<style>.w{stroke:currentColor;stroke-width:2;fill:none}.t{stroke:currentColor;stroke-width:1;fill:none;opacity:.5}.d{stroke:currentColor;stroke-width:2;fill:none;stroke-dasharray:6 4}.a{fill:currentColor;opacity:.15}.l{font-family:Georgia,serif;font-size:13px;fill:currentColor}</style>
<line x1="60" y1="190" x2="505" y2="190" class="t"/>
<line x1="60" y1="25" x2="60" y2="190" class="t"/>
<path d="M60.0,30.0 L61.5,30.3 L62.9,31.1 L64.4,32.5 L65.9,34.4 L67.3,36.9 L68.8,39.8 L70.3,43.2 L71.7,47.1 L73.2,51.4 L74.7,56.1 L76.1,61.2 L77.6,66.6 L79.1,72.2 L80.5,78.1 L82.0,84.3 L83.5,90.5 L84.9,96.9 L86.4,103.4 L87.9,109.9 L89.3,116.4 L90.8,122.9 L92.3,129.2 L93.7,135.4 L95.2,141.5 L96.7,147.3 L98.1,152.8 L99.6,158.1 L101.1,163.1 L102.5,167.7 L104.0,171.9 L105.5,175.7 L106.9,179.1 L108.4,182.1 L109.9,184.6 L111.3,186.6 L112.8,188.2 L114.3,189.3 L115.7,189.9 L117.2,190.0 L118.7,189.6 L120.1,188.8 L121.6,187.5 L123.1,185.8 L124.5,183.6 L126.0,181.1 L127.5,178.2 L128.9,174.9 L130.4,171.3 L131.9,167.4 L133.3,163.2 L134.8,158.8 L136.3,154.2 L137.7,149.5 L139.2,144.6 L140.7,139.6 L142.1,134.6 L143.6,129.6 L145.1,124.6 L146.5,119.6 L148.0,114.8 L149.5,110.0 L150.9,105.5 L152.4,101.1 L153.9,97.0 L155.3,93.1 L156.8,89.5 L158.3,86.2 L159.7,83.3 L161.2,80.7 L162.7,78.5 L164.1,76.6 L165.6,75.1 L167.1,74.1 L168.5,73.4 L170.0,73.2 L171.5,73.3 L172.9,73.9 L174.4,74.9 L175.9,76.3 L177.3,78.0 L178.8,80.1 L180.3,82.6 L181.7,85.4 L183.2,88.5 L184.7,91.9 L186.1,95.6 L187.6,99.5 L189.1,103.6 L190.5,107.9 L192.0,112.4 L193.5,117.0 L194.9,121.6 L196.4,126.3 L197.9,131.1 L199.3,135.8 L200.8,140.6 L202.3,145.2 L203.7,149.7 L205.2,154.2 L206.7,158.4 L208.1,162.5 L209.6,166.4 L211.1,170.0 L212.5,173.4 L214.0,176.5 L215.5,179.3 L216.9,181.8 L218.4,184.0 L219.9,185.9 L221.3,187.4 L222.8,188.6 L224.3,189.4 L225.7,189.9 L227.2,190.0 L228.7,189.8 L230.1,189.2 L231.6,188.3 L233.1,187.1 L234.5,185.5 L236.0,183.7 L237.5,181.6 L238.9,179.2 L240.4,176.6 L241.9,173.8 L243.3,170.7 L244.8,167.5 L246.3,164.2 L247.7,160.7 L249.2,157.2 L250.7,153.6 L252.1,149.9 L253.6,146.2 L255.1,142.6 L256.5,138.9 L258.0,135.4 L259.5,131.9 L260.9,128.6 L262.4,125.4 L263.9,122.4 L265.3,119.5 L266.8,116.9 L268.3,114.5 L269.7,112.3 L271.2,110.4 L272.7,108.7 L274.1,107.3 L275.6,106.2 L277.1,105.4 L278.5,104.9 L280.0,104.7 L281.5,104.8 L282.9,105.2 L284.4,105.9 L285.9,106.9 L287.3,108.1 L288.8,109.6 L290.3,111.4 L291.7,113.4 L293.2,115.7 L294.7,118.1 L296.1,120.8 L297.6,123.6 L299.1,126.6 L300.5,129.8 L302.0,133.0 L303.5,136.3 L304.9,139.8 L306.4,143.2 L307.9,146.7 L309.3,150.1 L310.8,153.6 L312.3,157.0 L313.7,160.3 L315.2,163.5 L316.7,166.7 L318.1,169.6 L319.6,172.5 L321.1,175.2 L322.5,177.7 L324.0,179.9 L325.5,182.0 L326.9,183.9 L328.4,185.5 L329.9,186.9 L331.3,188.0 L332.8,188.9 L334.3,189.5 L335.7,189.9 L337.2,190.0 L338.7,189.9 L340.1,189.5 L341.6,188.8 L343.1,187.9 L344.5,186.8 L346.0,185.5 L347.5,184.0 L348.9,182.3 L350.4,180.4 L351.9,178.3 L353.3,176.1 L354.8,173.8 L356.3,171.4 L357.7,168.9 L359.2,166.3 L360.7,163.6 L362.1,161.0 L363.6,158.3 L365.1,155.6 L366.5,153.0 L368.0,150.4 L369.5,147.8 L370.9,145.4 L372.4,143.0 L373.9,140.8 L375.3,138.7 L376.8,136.8 L378.3,135.0 L379.7,133.4 L381.2,132.0 L382.7,130.7 L384.1,129.7 L385.6,128.9 L387.1,128.3 L388.5,127.9 L390.0,127.7 L391.5,127.8 L392.9,128.0 L394.4,128.5 L395.9,129.2 L397.3,130.1 L398.8,131.2 L400.3,132.5 L401.7,133.9 L403.2,135.6 L404.7,137.4 L406.1,139.3 L407.6,141.4 L409.1,143.5 L410.5,145.8 L412.0,148.2 L413.5,150.6 L414.9,153.1 L416.4,155.6 L417.9,158.1 L419.3,160.7 L420.8,163.2 L422.3,165.7 L423.7,168.1 L425.2,170.5 L426.7,172.7 L428.1,174.9 L429.6,177.0 L431.1,179.0 L432.5,180.8 L434.0,182.5 L435.5,184.0 L436.9,185.4 L438.4,186.6 L439.9,187.6 L441.3,188.5 L442.8,189.1 L444.3,189.6 L445.7,189.9 L447.2,190.0 L448.7,189.9 L450.1,189.6 L451.6,189.2 L453.1,188.6 L454.5,187.8 L456.0,186.8 L457.5,185.7 L458.9,184.5 L460.4,183.1 L461.9,181.6 L463.3,180.0 L464.8,178.4 L466.3,176.6 L467.7,174.8 L469.2,172.9 L470.7,170.9 L472.1,169.0 L473.6,167.0 L475.1,165.1 L476.5,163.1 L478.0,161.2 L479.5,159.4 L480.9,157.6 L482.4,155.9 L483.9,154.2 L485.3,152.7 L486.8,151.3 L488.3,150.0 L489.7,148.8 L491.2,147.7 L492.7,146.8 L494.1,146.1 L495.6,145.4 L497.1,145.0 L498.5,144.7 L500.0,144.5" class="w"/>
<path d="M60.0,190.0 L61.5,189.7 L62.9,188.9 L64.4,187.5 L65.9,185.6 L67.3,183.2 L68.8,180.3 L70.3,177.0 L71.7,173.3 L73.2,169.1 L74.7,164.6 L76.1,159.8 L77.6,154.7 L79.1,149.3 L80.5,143.8 L82.0,138.1 L83.5,132.2 L84.9,126.4 L86.4,120.4 L87.9,114.5 L89.3,108.7 L90.8,102.9 L92.3,97.4 L93.7,91.9 L95.2,86.8 L96.7,81.8 L98.1,77.2 L99.6,72.9 L101.1,68.9 L102.5,65.3 L104.0,62.2 L105.5,59.4 L106.9,57.1 L108.4,55.3 L109.9,53.9 L111.3,53.0 L112.8,52.6 L114.3,52.7 L115.7,53.3 L117.2,54.3 L118.7,55.8 L120.1,57.7 L121.6,60.1 L123.1,62.9 L124.5,66.1 L126.0,69.7 L127.5,73.6 L128.9,77.8 L130.4,82.3 L131.9,87.1 L133.3,92.1 L134.8,97.3 L136.3,102.7 L137.7,108.1 L139.2,113.7 L140.7,119.3 L142.1,124.9 L143.6,130.4 L145.1,135.9 L146.5,141.3 L148.0,146.5 L149.5,151.6 L150.9,156.4 L152.4,161.1 L153.9,165.4 L155.3,169.5 L156.8,173.2 L158.3,176.6 L159.7,179.7 L161.2,182.4 L162.7,184.6 L164.1,186.5 L165.6,188.0 L167.1,189.1 L168.5,189.8 L170.0,190.0 L171.5,189.8 L172.9,189.3 L174.4,188.3 L175.9,187.0 L177.3,185.2 L178.8,183.2 L180.3,180.8 L181.7,178.1 L183.2,175.0 L184.7,171.8 L186.1,168.3 L187.6,164.6 L189.1,160.7 L190.5,156.6 L192.0,152.5 L193.5,148.2 L194.9,143.9 L196.4,139.6 L197.9,135.3 L199.3,131.0 L200.8,126.8 L202.3,122.7 L203.7,118.8 L205.2,115.0 L206.7,111.3 L208.1,107.9 L209.6,104.8 L211.1,101.9 L212.5,99.2 L214.0,96.9 L215.5,94.8 L216.9,93.1 L218.4,91.8 L219.9,90.7 L221.3,90.0 L222.8,89.7 L224.3,89.7 L225.7,90.1 L227.2,90.8 L228.7,91.9 L230.1,93.3 L231.6,95.0 L233.1,97.0 L234.5,99.3 L236.0,101.9 L237.5,104.7 L238.9,107.8 L240.4,111.1 L241.9,114.6 L243.3,118.2 L244.8,122.0 L246.3,125.9 L247.7,129.9 L249.2,133.9 L250.7,138.0 L252.1,142.1 L253.6,146.1 L255.1,150.1 L256.5,154.1 L258.0,157.9 L259.5,161.6 L260.9,165.2 L262.4,168.6 L263.9,171.8 L265.3,174.7 L266.8,177.5 L268.3,180.0 L269.7,182.3 L271.2,184.2 L272.7,185.9 L274.1,187.4 L275.6,188.5 L277.1,189.3 L278.5,189.8 L280.0,190.0 L281.5,189.9 L282.9,189.5 L284.4,188.8 L285.9,187.9 L287.3,186.6 L288.8,185.2 L290.3,183.4 L291.7,181.5 L293.2,179.3 L294.7,176.9 L296.1,174.4 L297.6,171.7 L299.1,168.9 L300.5,165.9 L302.0,162.9 L303.5,159.8 L304.9,156.7 L306.4,153.5 L307.9,150.4 L309.3,147.2 L310.8,144.2 L312.3,141.2 L313.7,138.3 L315.2,135.5 L316.7,132.8 L318.1,130.3 L319.6,128.0 L321.1,125.8 L322.5,123.9 L324.0,122.2 L325.5,120.7 L326.9,119.4 L328.4,118.4 L329.9,117.6 L331.3,117.1 L332.8,116.8 L334.3,116.8 L335.7,117.0 L337.2,117.5 L338.7,118.3 L340.1,119.3 L341.6,120.5 L343.1,121.9 L344.5,123.6 L346.0,125.5 L347.5,127.5 L348.9,129.8 L350.4,132.1 L351.9,134.7 L353.3,137.3 L354.8,140.1 L356.3,142.9 L357.7,145.8 L359.2,148.8 L360.7,151.7 L362.1,154.7 L363.6,157.7 L365.1,160.6 L366.5,163.5 L368.0,166.3 L369.5,169.0 L370.9,171.6 L372.4,174.1 L373.9,176.5 L375.3,178.7 L376.8,180.7 L378.3,182.5 L379.7,184.2 L381.2,185.7 L382.7,186.9 L384.1,188.0 L385.6,188.8 L387.1,189.4 L388.5,189.8 L390.0,190.0 L391.5,189.9 L392.9,189.7 L394.4,189.2 L395.9,188.5 L397.3,187.6 L398.8,186.6 L400.3,185.3 L401.7,183.9 L403.2,182.3 L404.7,180.6 L406.1,178.8 L407.6,176.8 L409.1,174.8 L410.5,172.6 L412.0,170.4 L413.5,168.2 L414.9,165.9 L416.4,163.6 L417.9,161.3 L419.3,159.0 L420.8,156.7 L422.3,154.5 L423.7,152.4 L425.2,150.4 L426.7,148.4 L428.1,146.6 L429.6,144.9 L431.1,143.3 L432.5,141.9 L434.0,140.6 L435.5,139.5 L436.9,138.5 L438.4,137.8 L439.9,137.2 L441.3,136.8 L442.8,136.6 L444.3,136.5 L445.7,136.7 L447.2,137.0 L448.7,137.6 L450.1,138.3 L451.6,139.2 L453.1,140.2 L454.5,141.4 L456.0,142.8 L457.5,144.2 L458.9,145.9 L460.4,147.6 L461.9,149.4 L463.3,151.4 L464.8,153.4 L466.3,155.4 L467.7,157.5 L469.2,159.7 L470.7,161.9 L472.1,164.0 L473.6,166.2 L475.1,168.3 L476.5,170.5 L478.0,172.5 L479.5,174.5 L480.9,176.4 L482.4,178.2 L483.9,180.0 L485.3,181.6 L486.8,183.1 L488.3,184.4 L489.7,185.7 L491.2,186.7 L492.7,187.7 L494.1,188.5 L495.6,189.1 L497.1,189.5 L498.5,189.8 L500.0,190.0" class="d"/>
<path d="M60.0,30.0 L61.5,30.0 L62.9,30.0 L64.4,30.0 L65.9,30.0 L67.3,30.1 L68.8,30.2 L70.3,30.3 L71.7,30.4 L73.2,30.5 L74.7,30.7 L76.1,31.0 L77.6,31.2 L79.1,31.6 L80.5,31.9 L82.0,32.3 L83.5,32.8 L84.9,33.3 L86.4,33.9 L87.9,34.5 L89.3,35.1 L90.8,35.8 L92.3,36.6 L93.7,37.4 L95.2,38.2 L96.7,39.1 L98.1,40.0 L99.6,41.0 L101.1,42.0 L102.5,43.0 L104.0,44.1 L105.5,45.2 L106.9,46.3 L108.4,47.4 L109.9,48.5 L111.3,49.7 L112.8,50.8 L114.3,52.0 L115.7,53.1 L117.2,54.3 L118.7,55.4 L120.1,56.5 L121.6,57.6 L123.1,58.7 L124.5,59.7 L126.0,60.8 L127.5,61.8 L128.9,62.7 L130.4,63.6 L131.9,64.5 L133.3,65.4 L134.8,66.2 L136.3,66.9 L137.7,67.6 L139.2,68.3 L140.7,68.9 L142.1,69.5 L143.6,70.0 L145.1,70.5 L146.5,70.9 L148.0,71.3 L149.5,71.6 L150.9,71.9 L152.4,72.2 L153.9,72.4 L155.3,72.6 L156.8,72.8 L158.3,72.9 L159.7,73.0 L161.2,73.1 L162.7,73.1 L164.1,73.1 L165.6,73.2 L167.1,73.2 L168.5,73.2 L170.0,73.2 L171.5,73.2 L172.9,73.2 L174.4,73.2 L175.9,73.2 L177.3,73.2 L178.8,73.3 L180.3,73.4 L181.7,73.5 L183.2,73.6 L184.7,73.7 L186.1,73.9 L187.6,74.1 L189.1,74.3 L190.5,74.6 L192.0,74.9 L193.5,75.2 L194.9,75.6 L196.4,76.0 L197.9,76.4 L199.3,76.9 L200.8,77.4 L202.3,77.9 L203.7,78.5 L205.2,79.1 L206.7,79.8 L208.1,80.4 L209.6,81.1 L211.1,81.9 L212.5,82.6 L214.0,83.4 L215.5,84.2 L216.9,85.0 L218.4,85.8 L219.9,86.6 L221.3,87.5 L222.8,88.3 L224.3,89.1 L225.7,90.0 L227.2,90.8 L228.7,91.6 L230.1,92.5 L231.6,93.3 L233.1,94.1 L234.5,94.8 L236.0,95.6 L237.5,96.3 L238.9,97.0 L240.4,97.7 L241.9,98.3 L243.3,98.9 L244.8,99.5 L246.3,100.1 L247.7,100.6 L249.2,101.1 L250.7,101.5 L252.1,102.0 L253.6,102.3 L255.1,102.7 L256.5,103.0 L258.0,103.3 L259.5,103.5 L260.9,103.8 L262.4,104.0 L263.9,104.1 L265.3,104.3 L266.8,104.4 L268.3,104.5 L269.7,104.6 L271.2,104.6 L272.7,104.7 L274.1,104.7 L275.6,104.7 L277.1,104.7 L278.5,104.7 L280.0,104.7 L281.5,104.7 L282.9,104.7 L284.4,104.7 L285.9,104.7 L287.3,104.8 L288.8,104.8 L290.3,104.8 L291.7,104.9 L293.2,105.0 L294.7,105.1 L296.1,105.2 L297.6,105.3 L299.1,105.5 L300.5,105.7 L302.0,105.9 L303.5,106.1 L304.9,106.4 L306.4,106.7 L307.9,107.0 L309.3,107.4 L310.8,107.7 L312.3,108.1 L313.7,108.6 L315.2,109.0 L316.7,109.5 L318.1,110.0 L319.6,110.5 L321.1,111.0 L322.5,111.5 L324.0,112.1 L325.5,112.7 L326.9,113.3 L328.4,113.9 L329.9,114.5 L331.3,115.1 L332.8,115.7 L334.3,116.3 L335.7,116.9 L337.2,117.5 L338.7,118.1 L340.1,118.7 L341.6,119.3 L343.1,119.9 L344.5,120.5 L346.0,121.0 L347.5,121.5 L348.9,122.1 L350.4,122.5 L351.9,123.0 L353.3,123.5 L354.8,123.9 L356.3,124.3 L357.7,124.7 L359.2,125.0 L360.7,125.4 L362.1,125.7 L363.6,126.0 L365.1,126.2 L366.5,126.5 L368.0,126.7 L369.5,126.9 L370.9,127.0 L372.4,127.2 L373.9,127.3 L375.3,127.4 L376.8,127.5 L378.3,127.6 L379.7,127.6 L381.2,127.7 L382.7,127.7 L384.1,127.7 L385.6,127.7 L387.1,127.7 L388.5,127.7 L390.0,127.7 L391.5,127.7 L392.9,127.7 L394.4,127.7 L395.9,127.7 L397.3,127.8 L398.8,127.8 L400.3,127.8 L401.7,127.9 L403.2,127.9 L404.7,128.0 L406.1,128.1 L407.6,128.2 L409.1,128.3 L410.5,128.4 L412.0,128.6 L413.5,128.8 L414.9,129.0 L416.4,129.2 L417.9,129.4 L419.3,129.6 L420.8,129.9 L422.3,130.2 L423.7,130.5 L425.2,130.8 L426.7,131.2 L428.1,131.5 L429.6,131.9 L431.1,132.3 L432.5,132.7 L434.0,133.1 L435.5,133.5 L436.9,133.9 L438.4,134.4 L439.9,134.8 L441.3,135.3 L442.8,135.7 L444.3,136.2 L445.7,136.6 L447.2,137.0 L448.7,137.5 L450.1,137.9 L451.6,138.4 L453.1,138.8 L454.5,139.2 L456.0,139.6 L457.5,140.0 L458.9,140.4 L460.4,140.7 L461.9,141.1 L463.3,141.4 L464.8,141.7 L466.3,142.0 L467.7,142.3 L469.2,142.6 L470.7,142.8 L472.1,143.0 L473.6,143.2 L475.1,143.4 L476.5,143.6 L478.0,143.8 L479.5,143.9 L480.9,144.0 L482.4,144.1 L483.9,144.2 L485.3,144.3 L486.8,144.4 L488.3,144.4 L489.7,144.4 L491.2,144.5 L492.7,144.5 L494.1,144.5 L495.6,144.5 L497.1,144.5 L498.5,144.5 L500.0,144.5" class="t"/>
<text x="54" y="35" class="l" text-anchor="end">100%</text>
<text x="54" y="194" class="l" text-anchor="end">0</text>
<text x="280" y="208" class="l" text-anchor="middle">1 cycle</text>
<text x="500" y="208" class="l" text-anchor="end">2 cycles</text>
<line x1="280" y1="186" x2="280" y2="194" class="t"/>
<text x="66" y="20" class="l" text-anchor="start">capacitor full</text>
<text x="120" y="226" class="l" text-anchor="middle">inductor full</text>
<line x1="118" y1="212" x2="118" y2="60" class="t"/>
</svg>
{{< /circuit >}}

A charged capacitor connected to an inductor starts to discharge. When its voltage reaches zero, the inductor's current is at its peak and holds the energy. The current keeps flowing and charges the capacitor the other way. A full cycle takes \(2\pi\sqrt{LC}\), and the energy moves from one part to the other in a quarter of that.

Setting the two energies equal gives the peak current:

$$\tfrac{1}{2}CV^2 = \tfrac{1}{2}LI^2$$

$$I_{peak} = \frac{V_{peak}}{Z_0}, \qquad Z_0 = \sqrt{\frac{L}{C}}$$

\(Z_0\) is the **characteristic impedance** of the tank. For 10 µH and 1 nF it is 100 Ω, so a tank charged to 100 V rings at 1.6 MHz with a peak current of 1 A.

[Q]({{< relref "/docs/fundamentals/ac-impedance/resonance-and-q" >}}) says how much survives each trip. The energy left after one cycle is about \(e^{-2\pi/Q}\):

| Q | Energy left after one cycle |
|---|---|
| 5 | 28% |
| 10 | 53% |
| 100 | 94% |

## Why Converters Use It: Soft Switching

A MOSFET's output capacitance charges to the supply voltage while the transistor is off. In **hard switching**, the transistor turns on and burns that stored energy in its own channel. With 200 pF at 400 V, treated as a fixed capacitance:

$$\tfrac{1}{2}CV^2 = 16\ \mathrm{\mu J}$$

per switching, or 1.6 W at 100 kHz.

This is in addition to the loss from voltage and current overlapping during the switching edge. Both rise with frequency, which limits how small the magnetics can get.

**Zero-voltage switching (ZVS)** has an inductor pull the charge out first. During a short dead time, when both transistors in a half-bridge are off, the inductor's current swings the switch node to the other rail. The next transistor then turns on with almost no voltage across it.

It only works if there is enough current. For a half-bridge with 200 pF per transistor at 400 V and 0.5 A in the inductor:

$$t_{dead} \ge \frac{2 C V}{I} = 320\ \text{ns}$$

The matching trick, **zero-current switching (ZCS)**, turns a device off when its current has already reached zero. It mainly helps diodes and IGBTs.

## Where It Shows Up

### Quasi-Resonant Flyback

After a flyback transformer has emptied its energy, its magnetizing inductance rings with the switch's capacitance. A quasi-resonant controller waits for the bottom of a ring, the "valley", before it turns on. The voltage is lower there, so less energy is lost.

### LLC Converter

Named after its three resonant parts: a series inductor \(L_r\), the transformer's magnetizing inductance \(L_m\), and a series capacitor \(C_r\). A half-bridge drives them with a square wave, and the output is controlled by changing the frequency, not the duty cycle.

$$f_r = \frac{1}{2\pi\sqrt{L_r C_r}}$$

$$f_p = \frac{1}{2\pi\sqrt{(L_r + L_m) C_r}}$$

With \(L_r\) = 50 µH, \(L_m\) = 250 µH, and \(C_r\) = 47 nF, those are 104 kHz and 42 kHz.

- **At \(f_r\)**, \(L_r\) and \(C_r\) cancel, so the tank's gain is close to 1 at any load. Converters are usually designed to run near here
- **Above \(f_r\)**, the gain falls below 1
- **Below \(f_r\)**, the gain can rise above 1, up to a peak that depends on load

Two "parasitics" become useful parts. Magnetizing current provides the current for ZVS, even at no load. Leakage inductance can serve as \(L_r\), so some LLC transformers are wound to have *more* leakage. TI's [LLC design guide](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/1024/slup263.pdf), ST's [AN2644](https://www.st.com/resource/en/application_note/cd00174208-an-introduction-to-llc-resonant-halfbridge-converter-stmicroelectronics.pdf), and onsemi's [AN-4151](https://www.onsemi.com/pub/Collateral/AN-4151.pdf) go further.

### Wireless Power

Two coils separated by air are a transformer with very poor coupling. Most of each coil's inductance is leakage, which would block the current. A capacitor on each side resonates with that inductance and cancels it.

With the best possible load, the efficiency of the coils depends only on the coupling \(k\) and the Q of each coil ([derivation](https://pmc.ncbi.nlm.nih.gov/articles/PMC3969023)):

$$\eta_{max} = \frac{x^2}{\left(1+\sqrt{1+x^2}\right)^2}$$

$$x = k\sqrt{Q_1 Q_2}$$

With a Q of 100 in both coils:

| Coupling k | Best efficiency of the coils |
|---|---|
| 0.3 | 94% |
| 0.05 | 67% |
| 0.01 | 17% |

High Q makes up for poor coupling, but only so far. Resonance does not create energy or improve the coupling. It cancels the reactance that was in the way.

## Tips

- **Choose capacitors for current as well as voltage** — the whole circulating current flows in a resonant capacitor. C0G ceramic and polypropylene film have low loss. X7R loses capacitance under voltage, which moves the resonance
- **Expect the tank's resonance to be off by the tolerances** — 10% on both L and C moves the frequency by up to about 10%
- **Compare switching loss saved with conduction loss added** — circulating current heats the windings and transistors even when it delivers no power

## Caveats

- **An LLC converter must stay on the inductive side of its gain peak** — on the other side, ZVS is lost and the transistors can fail. An overload or a sagging input can push it there
- **ZVS is easily lost at light load** — in converters that depend on load current for it, there may be too little to swing the node. The output capacitance also varies strongly with voltage, so the fixed-value estimate above is only a guide
- **The gain of exactly 1 is for an ideal tank** — leakage on the secondary side raises it a little
- **Two strongly coupled resonant coils split into two resonances** — moving the coils closer can *reduce* the power at the original frequency

> [!WARNING]
> **A resonant circuit can hold much more voltage than its supply.** At resonance, a series tank multiplies the drive voltage by Q: 12 V into a tank with a Q of 50 puts about 600 V across the capacitor. Rate the parts and probes for the tank voltage, not the supply. In a mains-powered converter the tank is also live, and the bulk capacitor stays charged after the power is removed.

> [!WARNING]
> **Wireless power coils heat metal nearby.** Coins, keys, and rings between the coils can get hot enough to burn. Commercial chargers include foreign object detection. A bare experimental coil has none.

## In Practice

- **A switch node that slopes to the other rail before the gate rises** shows ZVS. A node that jumps as the gate rises shows hard switching
- **A rounded, near-sine current in a power converter** usually indicates a resonant design, not a failing inductor
- **A resonant converter whose frequency moves with load or input voltage** is regulating normally
- **A wireless link that weakens when one coil is moved closer** is often showing frequency splitting, not a fault
