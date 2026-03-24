// ===== Toast Notifications =====
function showToast(msg, type = 'success') {
  const container = document.getElementById('toast-container') || (() => {
    const d = document.createElement('div');
    d.id = 'toast-container';
    d.style.cssText = 'position:fixed;top:80px;right:20px;z-index:9999;display:flex;flex-direction:column;gap:10px;';
    document.body.appendChild(d);
    return d;
  })();

  const toast = document.createElement('div');
  const bg = type === 'success' ? '#22c55e' : type === 'error' ? '#ef4444' : '#f59e0b';
  toast.style.cssText = `background:${bg};color:white;padding:12px 20px;border-radius:10px;font-size:14px;font-weight:500;box-shadow:0 8px 25px rgba(0,0,0,0.3);transform:translateX(100px);opacity:0;transition:all 0.3s;max-width:300px;`;
  toast.textContent = msg;
  container.appendChild(toast);

  requestAnimationFrame(() => {
    toast.style.transform = 'translateX(0)';
    toast.style.opacity = '1';
  });

  setTimeout(() => {
    toast.style.transform = 'translateX(100px)';
    toast.style.opacity = '0';
    setTimeout(() => toast.remove(), 300);
  }, 3500);
}

// ===== Auto-dismiss alerts =====
document.querySelectorAll('.alert').forEach(alert => {
  setTimeout(() => {
    alert.style.transition = 'opacity 0.5s';
    alert.style.opacity = '0';
    setTimeout(() => alert.remove(), 500);
  }, 4000);
});

// ===== Navbar scroll effect =====
const navbar = document.querySelector('.main-navbar');
if (navbar) {
  window.addEventListener('scroll', () => {
    if (window.scrollY > 20) {
      navbar.style.boxShadow = '0 4px 30px rgba(0,0,0,0.4)';
    } else {
      navbar.style.boxShadow = 'none';
    }
  });
}

// ===== Cart button feedback =====
document.querySelectorAll('.add-cart-btn').forEach(btn => {
  btn.addEventListener('click', function(e) {
    const text = this.querySelector('.btn-text');
    if (text) {
      const orig = text.textContent;
      text.textContent = 'Added!';
      this.style.background = '#22c55e';
      setTimeout(() => {
        text.textContent = orig;
        this.style.background = '';
      }, 1500);
    }
  });
});

// ===== Quantity inputs =====
document.querySelectorAll('.qty-input').forEach(input => {
  input.addEventListener('change', function() {
    const min = parseInt(this.min) || 1;
    const max = parseInt(this.max) || 99;
    let val = parseInt(this.value) || 1;
    this.value = Math.min(Math.max(val, min), max);
  });
});

// ===== Image preview =====
const imageInput = document.getElementById('id_image');
if (imageInput) {
  imageInput.addEventListener('change', function() {
    const file = this.files[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = e => {
        let preview = document.getElementById('img-preview');
        if (!preview) {
          preview = document.createElement('img');
          preview.id = 'img-preview';
          preview.style.cssText = 'width:100%;max-height:200px;object-fit:cover;border-radius:10px;margin-top:10px;';
          this.parentNode.appendChild(preview);
        }
        preview.src = e.target.result;
      };
      reader.readAsDataURL(file);
    }
  });
}

// ===== Razorpay payment handler =====
window.handleRazorpayPayment = function(orderData) {
  const options = {
    key: orderData.key,
    amount: orderData.amount,
    currency: 'INR',
    name: 'BazaarX',
    description: 'Order Payment',
    order_id: orderData.order_id,
    handler: function(response) {
      document.getElementById('payment_id').value = response.razorpay_payment_id;
      document.getElementById('order_id').value = response.razorpay_order_id;
      document.getElementById('payment-form').submit();
    },
    prefill: {
      name: orderData.name || '',
      email: orderData.email || '',
    },
    theme: { color: '#ff6b35' },
    modal: {
      ondismiss: function() {
        showToast('Payment cancelled.', 'error');
      }
    }
  };
  const rzp = new Razorpay(options);
  rzp.open();
};

console.log('BazaarX JS loaded ✓');
